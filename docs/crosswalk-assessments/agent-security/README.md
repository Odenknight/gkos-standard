# Agent security and practitioner responsibilities

[Crosswalk assessments](../README.md) · Informative · GKOS v0.82.1 · 6 December 2026

Source graphic credited to Sumit Gupta (@sumonigupta).

## Which agent security skills leave reviewable evidence?

The first graphic maps security work to governed records. The companion breaks down practitioner responsibilities. Record tool provenance, checks, delegated scope, reviewer disposition and observed effects. Separate an agent proposal from permission to invoke a tool.

## What remains external

Operators secure identities, isolate tools, scan dependencies, monitor behavior and test defenses. A recorded tool identifier cannot prove which executable ran.

## Proposed verification

Approve read access in a test tenant. Request a write through a delegated tool and verify refusal, an unchanged target and a receipt. Repeat a permitted read to rule out blanket denial.

## Requirement references

Read `GKOS-AUTHUSE-004` · `GKOS-EFFECT-002` · `GKOS-AUTHUSE-005` in the [published registry](https://github.com/Odenknight/gkos-standard/blob/v0.82.1/requirements/REGISTRY.md). These anchors identify relevant controls. The exercise is a local proposal.

## Graphics

![Agent security and practitioner responsibilities — crosswalk](crosswalk.png)

![Agent security and practitioner responsibilities — responsibilities](responsibilities.png)

Use the skills matrix to assign an operator and an evidence consumer. For example, a scanner operator supplies findings, a reviewer disposes of them and a deployment owner verifies the resulting restriction. A missing finding is ambiguous until scan scope is known.
