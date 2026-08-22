---
name: delegate
description: "Use only when the user explicitly invokes $delegate or asks to delegate selected subtasks."
disable-model-invocation: true
---

# Delegate

The current agent owns the overall request. Delegate only selected work whose expected savings exceed dispatch and review overhead.

## Rules

- Never delegate automatically, hand off the whole request, or delegate the final answer.
- Default to one flat worker. The worker must not delegate, create subagents, or create tasks.
- Keep planning, integration, consequential judgment, risky mutations, and user communication with the current agent.
- Give the worker only relevant context and the minimum required authority. Never pass secrets or unrelated repository data.
- Do not expand the user's permission for deployments, production changes, messages, purchases, deletion, or external data mutation.
- Honor a user-pinned provider, model, effort, or worker count. Do not silently substitute.

## Dispatch

1. Inspect enough context to split the work into `keep` and `delegate`.
2. Keep tiny, ambiguous, tightly coupled, or high-risk work. Prefer delegation for bounded implementation, mechanical changes, focused research, tests, or stable repeated work.
3. Select the worker:
   - Pinned model: use it. Check availability only when uncertain; skip automatic selection and roster refresh.
   - Pinned provider: choose a current eligible model from that provider.
   - Unpinned: run `python3 scripts/delegate-roster.py status --refresh-if-stale`, then choose the cheapest eligible worker likely to pass once.
4. Give the worker a compact contract containing the goal, relevant context, in/out scope, allowed mutations, acceptance checks, required verification, stop conditions, and return format. End it with: `Do not delegate, create subagents, create tasks, or broaden scope.`
5. Use a native flat subagent when it supports the chosen Codex model. Otherwise use `scripts/delegate-run.py`. Create a visible Codex task only when the user explicitly asks for a separate task or thread.
6. Inspect artifacts and verification evidence. Fix or reassign only failed slices, integrate the result, and continue the main task.

## Selection policy

- OpenCode models must have zero input and output prices in the current cache. A model name alone does not override this rule.
- Antigravity (`agy`) may automatically select only Gemini models. Other models require an explicit user choice.
- Claude is explicit-only.
- Codex models and efforts come from current availability, not a fixed list.
- Treat `quota_pressure` as `normal`, `conserve`, `avoid`, `unavailable`, or `unknown`. Do not claim exact remaining quota without provider evidence.
- Use low effort for mechanical work, medium by default, and high for bounded ambiguity or failure-sensitive work. Use higher settings only when requested or clearly justified.
- If no eligible worker is likely to save cost or time, keep the subtask and say so briefly.

## Review

- Low risk: inspect the output or diff and run focused checks.
- Medium risk: inspect every changed surface and run relevant tests or samples.
- High risk: keep it with the current agent, or use a small pilot before scaling.
- Do not repeat the worker's entire task by default. Review evidence and investigate anomalies.

## Conditional guidance

Read [references/delegation-policy.md](references/delegation-policy.md) only for repeated batches, unclear unpinned selection, or complicated scope and permissions. Do not read it for a routine delegation with a pinned worker.

Stable policy lives in `config/defaults.json`. Machine-specific subscription, promotion, and quota overrides live in the ignored repository-root `.ai-stack.local.json`. Discovery cache lives in `.ai-stack-state/`.

Useful commands from this skill directory:

```bash
python3 scripts/delegate-roster.py status --refresh-if-stale
python3 scripts/delegate-roster.py refresh --provider opencode
python3 scripts/delegate-run.py --provider opencode --model provider/model --cwd /absolute/project/path --task-file /absolute/task-contract.md
```

Use `--dry-run` to inspect a worker command without invoking a model.
