#!/usr/bin/env python3
"""Cache local delegation providers and models without running inference."""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


SKILL_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = Path(__file__).resolve().parents[3]
DEFAULTS_PATH = SKILL_ROOT / "config" / "defaults.json"
LOCAL_PATH = REPO_ROOT / ".ai-stack.local.json"
STATE_DIR = REPO_ROOT / ".ai-stack-state"
CACHE_PATH = STATE_DIR / "delegate-roster.json"
PROVIDERS = ("codex", "agy", "opencode", "claude")
QUOTA_STATES = {"normal", "conserve", "avoid", "unavailable", "unknown"}
ANSI_RE = re.compile(r"\x1b\[[0-?]*[ -/]*[@-~]")


def load_json(path: Path, fallback: Any) -> Any:
    if not path.exists():
        return fallback
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Cannot read {path}: {exc}") from exc


def deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    merged = dict(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = deep_merge(merged[key], value)
        else:
            merged[key] = value
    return merged


def load_config() -> dict[str, Any]:
    defaults = load_json(DEFAULTS_PATH, {})
    local = load_json(LOCAL_PATH, {})
    config = deep_merge(defaults, local)
    provider_configs = config.get("selection", {}).get("providers", {})
    for provider in PROVIDERS:
        if provider not in provider_configs:
            raise SystemExit(f"Missing provider configuration: {provider}")
        quota = provider_configs[provider].get("quota_pressure", "unknown")
        if quota not in QUOTA_STATES:
            choices = ", ".join(sorted(QUOTA_STATES))
            raise SystemExit(f"Invalid quota_pressure for {provider}: {quota!r}; use: {choices}")
    return config


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def iso_now() -> str:
    return utc_now().isoformat(timespec="seconds")


def run_command(command: list[str], timeout: int) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        command,
        check=False,
        capture_output=True,
        text=True,
        timeout=timeout,
        env={**os.environ, "NO_COLOR": "1"},
    )


def binary_for(provider_config: dict[str, Any]) -> str | None:
    command = str(provider_config.get("command", ""))
    if not command:
        return None
    return shutil.which(command)


def version_for(binary: str) -> str | None:
    try:
        result = run_command([binary, "--version"], 10)
    except (OSError, subprocess.TimeoutExpired):
        return None
    output = (result.stdout or result.stderr).strip().splitlines()
    return output[0] if result.returncode == 0 and output else None


def automatic_provider_eligible(provider_config: dict[str, Any], installed: bool) -> bool:
    quota = provider_config.get("quota_pressure", "unknown")
    return bool(
        installed
        and provider_config.get("eligible_when_unpinned", False)
        and not provider_config.get("explicit_only", False)
        and quota not in {"avoid", "unavailable"}
    )


def matches_allowed_model(model_id: str, provider_config: dict[str, Any]) -> bool:
    patterns = provider_config.get("allowed_model_patterns")
    if not patterns:
        return True
    return any(re.search(pattern, model_id) for pattern in patterns)


def discover_codex(binary: str, provider_config: dict[str, Any]) -> dict[str, Any]:
    codex_root = Path(os.environ.get("CODEX_HOME", str(Path.home() / ".codex")))
    model_cache = load_json(codex_root / "models_cache.json", {})
    models = []
    for item in model_cache.get("models", []):
        model_id = item.get("slug") or item.get("id")
        if not model_id:
            continue
        efforts = [
            entry.get("effort")
            for entry in item.get("supported_reasoning_levels", [])
            if entry.get("effort")
        ]
        models.append(
            {
                "id": model_id,
                "name": item.get("display_name") or model_id,
                "efforts": efforts,
                "default_effort": item.get("default_reasoning_level"),
                "eligible_when_unpinned": matches_allowed_model(model_id, provider_config),
            }
        )

    authenticated = None
    try:
        auth = run_command([binary, "login", "status"], 10)
        authenticated = auth.returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        pass
    return {
        "authenticated": authenticated,
        "model_source": str(codex_root / "models_cache.json"),
        "models": models,
    }


def discover_agy(binary: str, provider_config: dict[str, Any]) -> dict[str, Any]:
    result = run_command([binary, "models"], 45)
    if result.returncode != 0:
        raise RuntimeError((result.stderr or result.stdout).strip() or "agy models failed")
    model_ids = []
    for raw_line in result.stdout.splitlines():
        line = ANSI_RE.sub("", raw_line).strip()
        if not line or line.lower().startswith("available"):
            continue
        model_id = line.split()[0]
        if re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]*", model_id):
            model_ids.append(model_id)
    return {
        "authenticated": None,
        "model_source": "agy models",
        "supported_efforts": ["low", "medium", "high"],
        "models": [
            {
                "id": model_id,
                "name": model_id,
                "eligible_when_unpinned": matches_allowed_model(model_id, provider_config),
            }
            for model_id in sorted(set(model_ids))
        ],
    }


def decode_opencode_models(output: str) -> list[dict[str, Any]]:
    lines = output.splitlines()
    decoder = json.JSONDecoder()
    models: list[dict[str, Any]] = []
    for index, raw_line in enumerate(lines):
        model_id = ANSI_RE.sub("", raw_line).strip()
        if not re.fullmatch(r"[A-Za-z0-9_.-]+/[^\s]+", model_id):
            continue
        remainder = "\n".join(lines[index + 1 :]).lstrip()
        try:
            metadata, _ = decoder.raw_decode(remainder)
        except json.JSONDecodeError:
            continue
        if isinstance(metadata, dict):
            metadata["_listed_id"] = model_id
            models.append(metadata)
    return models


def is_zero(value: Any) -> bool:
    try:
        return float(value) == 0
    except (TypeError, ValueError):
        return False


def discover_opencode(binary: str, provider_config: dict[str, Any]) -> dict[str, Any]:
    result = run_command(
        [binary, "models", "opencode", "--refresh", "--verbose", "--pure"], 75
    )
    if result.returncode != 0:
        raise RuntimeError((result.stderr or result.stdout).strip() or "opencode models failed")
    preferred = set(provider_config.get("preferred_models", []))
    models = []
    for metadata in decode_opencode_models(result.stdout):
        model_id = metadata.get("_listed_id") or metadata.get("id")
        cost = metadata.get("cost") if isinstance(metadata.get("cost"), dict) else {}
        zero_input = is_zero(cost.get("input"))
        zero_output = is_zero(cost.get("output"))
        eligible = matches_allowed_model(model_id, provider_config)
        if provider_config.get("require_zero_input_cost", False):
            eligible = eligible and zero_input
        if provider_config.get("require_zero_output_cost", False):
            eligible = eligible and zero_output
        if metadata.get("status") not in {None, "active"}:
            eligible = False
        models.append(
            {
                "id": model_id,
                "name": metadata.get("name") or model_id,
                "status": metadata.get("status"),
                "cost": {
                    "input": cost.get("input"),
                    "output": cost.get("output"),
                },
                "eligible_when_unpinned": eligible,
                "preferred": model_id in preferred,
            }
        )
    return {
        "authenticated": None,
        "model_source": "opencode models opencode --refresh --verbose --pure",
        "models": models,
    }


def discover_claude(binary: str, _provider_config: dict[str, Any]) -> dict[str, Any]:
    authenticated = None
    try:
        auth = run_command([binary, "auth", "status"], 10)
        authenticated = auth.returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        pass
    return {
        "authenticated": authenticated,
        "model_source": "explicit user selection",
        "models": [],
    }


DISCOVERERS = {
    "codex": discover_codex,
    "agy": discover_agy,
    "opencode": discover_opencode,
    "claude": discover_claude,
}


def refresh_provider(provider: str, config: dict[str, Any]) -> dict[str, Any]:
    provider_config = config["selection"]["providers"][provider]
    binary = binary_for(provider_config)
    installed = binary is not None
    record: dict[str, Any] = {
        "checked_at": iso_now(),
        "command": provider_config.get("command"),
        "binary": binary,
        "installed": installed,
        "version": version_for(binary) if binary else None,
        "explicit_only": bool(provider_config.get("explicit_only", False)),
        "eligible_when_unpinned": automatic_provider_eligible(provider_config, installed),
        "quota_pressure": provider_config.get("quota_pressure", "unknown"),
        "preferred_models": provider_config.get("preferred_models", []),
        "models": [],
    }
    if not binary:
        return record
    try:
        record.update(DISCOVERERS[provider](binary, provider_config))
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as exc:
        record["error"] = str(exc)
    provider_auto = record["eligible_when_unpinned"]
    for model in record.get("models", []):
        model["eligible_when_unpinned"] = bool(
            provider_auto and model.get("eligible_when_unpinned", True)
        )
    return record


def load_cache(config: dict[str, Any]) -> dict[str, Any]:
    return load_json(
        CACHE_PATH,
        {
            "schema_version": 1,
            "generated_at": None,
            "ttl_seconds": config.get("cache_ttl_seconds", 21600),
            "providers": {},
        },
    )


def write_cache(cache: dict[str, Any]) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    CACHE_PATH.write_text(json.dumps(cache, indent=2) + "\n", encoding="utf-8")


def refresh(providers: list[str], config: dict[str, Any]) -> dict[str, Any]:
    cache = load_cache(config)
    cache["schema_version"] = 1
    cache["ttl_seconds"] = config.get("cache_ttl_seconds", 21600)
    cache.setdefault("providers", {})
    for provider in providers:
        cache["providers"][provider] = refresh_provider(provider, config)
    cache["generated_at"] = iso_now()
    write_cache(cache)
    return cache


def is_stale(record: dict[str, Any] | None, ttl_seconds: int) -> bool:
    if not record or not record.get("checked_at"):
        return True
    try:
        checked = datetime.fromisoformat(record["checked_at"])
    except (TypeError, ValueError):
        return True
    return (utc_now() - checked).total_seconds() >= ttl_seconds


def print_status(cache: dict[str, Any], providers: list[str]) -> None:
    print(f"Roster: {CACHE_PATH}")
    print(f"Generated: {cache.get('generated_at') or 'never'}")
    for provider in providers:
        record = cache.get("providers", {}).get(provider)
        if not record:
            print(f"{provider}: not checked")
            continue
        models = record.get("models", [])
        eligible = [model for model in models if model.get("eligible_when_unpinned")]
        preferred = [model["id"] for model in eligible if model.get("preferred")]
        summary = (
            f"{provider}: installed={str(record.get('installed', False)).lower()} "
            f"auto={str(record.get('eligible_when_unpinned', False)).lower()} "
            f"quota={record.get('quota_pressure', 'unknown')} "
            f"models={len(models)} eligible={len(eligible)}"
        )
        if record.get("error"):
            summary += f" error={record['error']}"
        print(summary)
        if preferred:
            print(f"  preferred: {', '.join(preferred)}")
        if len(providers) == 1:
            for model in models:
                marker = "eligible" if model.get("eligible_when_unpinned") else "explicit-only"
                cost = model.get("cost")
                suffix = f" cost={cost}" if cost else ""
                print(f"  {model['id']} [{marker}]{suffix}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="action", required=True)

    refresh_parser = subparsers.add_parser("refresh", help="Refresh discovery cache")
    refresh_parser.add_argument("--provider", choices=PROVIDERS)
    refresh_parser.add_argument("--json", action="store_true")

    status_parser = subparsers.add_parser("status", help="Read cached discovery state")
    status_parser.add_argument("--provider", choices=PROVIDERS)
    status_parser.add_argument("--refresh-if-stale", action="store_true")
    status_parser.add_argument("--json", action="store_true")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    config = load_config()
    providers = [args.provider] if args.provider else list(PROVIDERS)

    if args.action == "refresh":
        cache = refresh(providers, config)
    else:
        cache = load_cache(config)
        if args.refresh_if_stale:
            ttl = int(config.get("cache_ttl_seconds", 21600))
            stale = [
                provider
                for provider in providers
                if is_stale(cache.get("providers", {}).get(provider), ttl)
            ]
            if stale:
                cache = refresh(stale, config)

    if args.json:
        selected = {
            "schema_version": cache.get("schema_version", 1),
            "generated_at": cache.get("generated_at"),
            "ttl_seconds": cache.get("ttl_seconds"),
            "providers": {
                provider: cache.get("providers", {}).get(provider) for provider in providers
            },
        }
        print(json.dumps(selected, indent=2))
    else:
        print_status(cache, providers)
    return 0


if __name__ == "__main__":
    sys.exit(main())
