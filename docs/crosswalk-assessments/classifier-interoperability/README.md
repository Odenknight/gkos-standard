# Classifier recommendations and governed effects

[Crosswalk assessments](../README.md) · Informative · GKOS v0.82.1 · 6 December 2026

Adapted from the 21 September 2026 classifier design review. Its optional GKX extension and conditional routing matrix remain design proposals. Applying a deterministic threshold to a captured score leaves the underlying inference uncertain. An agent acting as reviewer must separately satisfy applicable independence and escalation rules, including `GKOS-REVIEW-003`.

## Where does a classification become consequential?

Preserve the source identity, model and rule versions, suggested label and uncertainty. Bind disposition to evidence. Check scope again before routing, changing access or applying a persistent label. Reintroduce later corrections with their own standing.

## What remains external

Operators measure classifier accuracy, calibration, drift and subgroup errors. Identity providers establish principals. Storage and application adapters enforce actual effects. A high score conveys no delegated permission.

## Proposed verification

Submit a high-confidence label with expired authority. Preserve the suggestion and refuse the protected change. Repeat with valid authority and independently read the resulting state.

## Requirement references

Read `GKOS-REVIEW-002` · `GKOS-AUTHUSE-003` · `GKOS-EFFECT-002` · `GKOS-REENTRY-002` in the [published registry](https://github.com/Odenknight/gkos-standard/blob/v0.82.1/requirements/REGISTRY.md). These anchors identify relevant controls. The exercise is a local proposal.

## Graphics

![Classifier recommendations and governed effects — crosswalk](crosswalk.png)
