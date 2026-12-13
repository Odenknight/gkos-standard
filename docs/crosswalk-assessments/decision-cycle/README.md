# Decision cycles and interruptible execution

[Crosswalk assessments](../README.md) · Informative · GKOS v0.82.1 · 6 December 2026

Adapted from Phase VI, Engineering Operational Resilience, post 78, 10 November 2026.

## When can a changed decision still affect an action?

Capture the observation, assess contradictions, review the exact context and check authority again at execution. Feed observed effects back as new evidence. The human approval shown is one deployment choice subject to applicable human escalation rules.

## What remains external

The runner identifies the irreversible point. For interruptible work distinguish stop requested, acknowledged, stopped and residual effects. A revocation cannot undo an already committed effect.

## Proposed verification

Revoke authority before dispatch, during interruptible work and after commit. Expect refusal before dispatch, independent observation during interruption and a recorded recovery route after commit.

## Requirement references

Read `GKOS-AUTHUSE-002` · `GKOS-AUTHUSE-003` · `GKOS-AUTHUSE-006` · `GKOS-REENTRY-002` in the [published registry](https://github.com/Odenknight/gkos-standard/blob/v0.82.1/requirements/REGISTRY.md). These anchors identify relevant controls. The exercise is a local proposal.

## Graphics

![Decision cycles and interruptible execution — crosswalk](crosswalk.png)
