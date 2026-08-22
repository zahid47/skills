# Delegation policy

Read only for repeated batches, unclear unpinned worker selection, or complicated scope and permissions.

## Decide whether to delegate

Keep the work if delegation fails two of these tests:

- The subtask takes longer than dispatch plus review.
- Success can be checked objectively.
- The worker needs no broader authority.
- Likely rework is low enough to preserve savings.

When selecting an unpinned worker, rank candidates by eligibility, required tools, one-pass success probability, quota and monetary cost, then startup and review time. A free model is not cheaper if it causes a full second pass. Treat public benchmarks as broad hints; repeated results on the user's real work are better evidence.

If the user names an exact unavailable model, stop. If they name a model family and one current match is clear, state the exact model chosen. Do not silently resolve ambiguity.

## Worker contract

Include:

```markdown
# Delegated subtask

## Goal
One concrete outcome.

## Context and scope
Relevant facts and files. State what is in and out.

## Authority
Allowed reads, edits, commands, network use, and external mutations.

## Acceptance and verification
Observable completion checks and evidence to return.

## Stop conditions
Missing access, unsafe mutation, scope expansion, material ambiguity, or failed checks.

## Return
Summary, artifacts or files changed, verification results, and unresolved risks.
```

Append: `Work only on this subtask. Do not delegate, create subagents, create tasks or threads, or broaden scope.`

## Repeated work

Before a long classification, browser-review, lead, or data batch:

1. Define evidence, inclusion, exclusion, duplicate, and output rules.
2. Add positive, negative, and edge examples plus an escalation rule.
3. Delegate a small pilot.
4. Sample accepted, rejected, and low-confidence results.
5. Freeze the corrected rubric, then scale with checkpoints and resumable output.

Use this setup only when a meaningful batch can repay its cost. Stop scaling when errors show that the rubric itself is wrong.

## Review without duplication

- Code: inspect the diff and run focused tests. Broaden tests for cross-cutting changes.
- Research: check source quality, representative claims, and requested coverage.
- Browser or data batches: sample accepted and rejected items, then inspect every low-confidence case.
- Long batches: review checkpoints and aggregate counts; investigate anomalies.

The main agent owns the rubric, review, integration, and final answer.
