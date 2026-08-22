#!/usr/bin/env python3
"""Run one bounded delegated task through a selected local CLI."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ALIASES = {
    "antigravity": "agy",
    "claude-code": "claude",
}
COMMANDS = {
    "codex": "codex",
    "agy": "agy",
    "opencode": "opencode",
    "claude": "claude",
}
EFFORTS = {
    "codex": {"low", "medium", "high", "xhigh", "max", "ultra"},
    "agy": {"low", "medium", "high"},
    "claude": {"low", "medium", "high", "xhigh", "max"},
}
SKILL_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = Path(__file__).resolve().parents[3]
DEFAULTS_PATH = SKILL_ROOT / "config" / "defaults.json"
LOCAL_PATH = REPO_ROOT / ".ai-stack.local.json"
CACHE_PATH = REPO_ROOT / ".ai-stack-state" / "delegate-roster.json"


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
    return deep_merge(load_json(DEFAULTS_PATH, {}), load_json(LOCAL_PATH, {}))


def is_zero(value: Any) -> bool:
    try:
        return float(value) == 0
    except (TypeError, ValueError):
        return False


def enforce_local_policy(provider: str, model: str) -> None:
    config = load_config()
    provider_config = config.get("selection", {}).get("providers", {}).get(provider, {})
    if provider_config.get("quota_pressure") == "unavailable":
        raise SystemExit(f"Provider is marked unavailable in {LOCAL_PATH}: {provider}")
    if provider != "opencode" or not (
        provider_config.get("require_zero_input_cost", False)
        or provider_config.get("require_zero_output_cost", False)
    ):
        return

    cache = load_json(CACHE_PATH, {})
    record = cache.get("providers", {}).get("opencode")
    if not record or not record.get("checked_at"):
        raise SystemExit("OpenCode roster missing; refresh it before running a worker")
    try:
        checked = datetime.fromisoformat(record["checked_at"])
        age = (datetime.now(timezone.utc) - checked).total_seconds()
    except (TypeError, ValueError):
        age = float("inf")
    if age >= int(config.get("cache_ttl_seconds", 21600)):
        raise SystemExit("OpenCode roster is stale; refresh it before running a worker")

    match = next((item for item in record.get("models", []) if item.get("id") == model), None)
    if not match:
        raise SystemExit(f"OpenCode model is not in the current roster: {model}")
    cost = match.get("cost") if isinstance(match.get("cost"), dict) else {}
    if provider_config.get("require_zero_input_cost", False) and not is_zero(cost.get("input")):
        raise SystemExit(f"OpenCode model is not zero-cost for input: {model}")
    if provider_config.get("require_zero_output_cost", False) and not is_zero(cost.get("output")):
        raise SystemExit(f"OpenCode model is not zero-cost for output: {model}")


def read_task(args: argparse.Namespace) -> str:
    if args.task_file:
        try:
            task = Path(args.task_file).read_text(encoding="utf-8")
        except OSError as exc:
            raise SystemExit(f"Cannot read task file: {exc}") from exc
    elif args.prompt is not None:
        task = args.prompt
    elif not sys.stdin.isatty():
        task = sys.stdin.read()
    else:
        raise SystemExit("Provide --task-file, --prompt, or task text on stdin")
    if not task.strip():
        raise SystemExit("Task contract is empty")
    return task.strip()


def worker_prompt(task: str, read_only: bool) -> str:
    authority = (
        "Read-only. Do not modify files or external state."
        if read_only
        else "Modify only files and state explicitly authorized by the task contract."
    )
    return f"""You are a flat delegated worker. The main agent retains ownership of the overall user request.

{authority}
Work only on the delegated subtask below. Do not delegate, create subagents, create tasks or threads, broaden scope, deploy, publish, message people, purchase anything, or perform destructive actions unless the contract explicitly authorizes the exact action.

Return: concise summary, artifacts or files changed, verification evidence, and unresolved risks. Stop and report ambiguity instead of guessing beyond scope.

---

{task}
"""


def validate_value(label: str, value: str) -> None:
    if not value or "\x00" in value or "\n" in value or "\r" in value:
        raise SystemExit(f"Invalid {label}")


def build_command(
    provider: str,
    binary: str,
    model: str,
    effort: str | None,
    cwd: Path,
    read_only: bool,
    timeout: int,
    prompt: str,
) -> tuple[list[str], str | None, int | None]:
    if provider == "codex":
        command = [binary]
        if effort:
            command += ["-c", f'model_reasoning_effort="{effort}"']
        command += [
            "exec",
            "--ephemeral",
            "--cd",
            str(cwd),
            "--sandbox",
            "read-only" if read_only else "workspace-write",
            "--model",
            model,
            "-",
        ]
        return command, prompt, timeout

    if provider == "agy":
        command = [
            binary,
            "--print",
            "--model",
            model,
            "--mode",
            "plan" if read_only else "accept-edits",
            "--output-format",
            "json",
            "--disable-slash-commands",
            "--sandbox",
            "--print-timeout",
            f"{timeout}s",
        ]
        if effort:
            command += ["--effort", effort]
        return command, prompt, timeout + 15

    if provider == "opencode":
        command = [
            binary,
            "run",
            "--format",
            "json",
            "--dir",
            str(cwd),
            "--model",
            model,
        ]
        if effort:
            command += ["--variant", effort]
        command.append(prompt)
        return command, None, timeout

    command = [
        binary,
        "--print",
        "--model",
        model,
        "--permission-mode",
        "plan" if read_only else "acceptEdits",
        "--no-session-persistence",
        "--output-format",
        "json",
    ]
    if effort:
        command += ["--effort", effort]
    return command, prompt, timeout


def display_command(command: list[str], prompt: str) -> list[str]:
    return ["<task-contract>" if part == prompt else part for part in command]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--provider",
        required=True,
        choices=sorted(set(COMMANDS) | set(ALIASES)),
    )
    parser.add_argument("--model", required=True)
    parser.add_argument("--effort")
    parser.add_argument("--cwd", required=True)
    task_group = parser.add_mutually_exclusive_group()
    task_group.add_argument("--task-file")
    task_group.add_argument("--prompt")
    parser.add_argument("--read-only", action="store_true")
    parser.add_argument("--timeout", type=int, default=1800)
    parser.add_argument("--dry-run", action="store_true")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    provider = ALIASES.get(args.provider, args.provider)
    validate_value("model", args.model)
    if args.effort:
        validate_value("effort", args.effort)
        supported = EFFORTS.get(provider)
        if supported and args.effort not in supported:
            choices = ", ".join(sorted(supported))
            raise SystemExit(f"Unsupported {provider} effort {args.effort!r}; use: {choices}")
    if args.timeout < 1 or args.timeout > 21600:
        raise SystemExit("--timeout must be between 1 and 21600 seconds")

    cwd = Path(args.cwd).expanduser().resolve()
    if not cwd.is_dir():
        raise SystemExit(f"Working directory does not exist: {cwd}")
    binary = shutil.which(COMMANDS[provider])
    if not binary:
        raise SystemExit(f"Provider CLI is not installed: {COMMANDS[provider]}")
    enforce_local_policy(provider, args.model)

    task = read_task(args)
    prompt = worker_prompt(task, args.read_only)
    command, stdin_text, process_timeout = build_command(
        provider,
        binary,
        args.model,
        args.effort,
        cwd,
        args.read_only,
        args.timeout,
        prompt,
    )

    if args.dry_run:
        print(
            json.dumps(
                {
                    "provider": provider,
                    "model": args.model,
                    "effort": args.effort,
                    "cwd": str(cwd),
                    "read_only": args.read_only,
                    "timeout_seconds": process_timeout,
                    "prompt_transport": "stdin" if stdin_text is not None else "argv",
                    "task_characters": len(task),
                    "command": display_command(command, prompt),
                },
                indent=2,
            )
        )
        return 0

    try:
        result = subprocess.run(
            command,
            input=stdin_text,
            text=True,
            capture_output=True,
            check=False,
            cwd=cwd,
            timeout=process_timeout,
            env={**os.environ, "NO_COLOR": "1"},
        )
    except subprocess.TimeoutExpired as exc:
        print(f"Delegated worker timed out after {process_timeout} seconds", file=sys.stderr)
        if exc.stdout:
            print(exc.stdout, end="", file=sys.stdout)
        if exc.stderr:
            print(exc.stderr, end="", file=sys.stderr)
        return 124

    if result.stdout:
        print(result.stdout, end="")
    if result.stderr:
        print(result.stderr, end="", file=sys.stderr)
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
