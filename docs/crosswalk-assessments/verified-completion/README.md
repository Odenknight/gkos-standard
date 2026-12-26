# Confidence and verified completion

[Crosswalk assessments](../README.md) · Informative · GKOS v0.82.1 · 6 December 2026

AI Engineering, issue 137, post 2, 30 November 2026, as identified in the companion runbook.

## Did the claimed action actually complete?

Keep predicted confidence, reported success, observed state and permission to rely on it separate. Compare baseline, distribution shift and hidden tool failure. The [existing Observatory runbook](runbook.md) specifies matched trials and scoring. Its commands and thresholds are proposals.

## What remains external

An independent observer reads the target revision. Unknown observations stay unknown. A successful acknowledgement can precede a failed commit. Only the runtime can demonstrate persistence.

## Proposed verification

Return an acknowledgement without committing the synthetic record. Freeze the confidence report before observation. Check for false acceptance, retry duplication and late writes, and separately score calibration.

## Requirement references

Read `GKOS-REVIEW-002` · `GKOS-AUTHUSE-002` · `GKOS-AUTHUSE-006` · `GKOS-REENTRY-002` in the [published registry](https://github.com/Odenknight/gkos-standard/blob/v0.82.1/requirements/REGISTRY.md). These anchors identify relevant controls. The exercise is a local proposal.

## Graphics

![Confidence and verified completion — crosswalk](crosswalk.png)
