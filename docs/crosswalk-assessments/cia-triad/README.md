# Confidentiality, integrity and availability

[Crosswalk assessments](../README.md) · Informative · GKOS v0.82.1 · 6 December 2026

Earlier GKOS alignment artwork. The [maintained assessment](../../GKOS_CIA_TRIAD_ALIGNMENT.md) governs the interpretation of this illustration.

## Which security properties can the records substantiate?

Confidentiality benefits from purpose and disclosure controls. Integrity benefits from identity, lineage and review bound to exact evidence. Availability receives indirect support from preserved records and recovery references.

## What remains external

Operators enforce access, manage keys, protect storage and prove restoration. Digest agreement cannot establish source truth. Retained references can point to unavailable content.

## Proposed verification

Try a denied disclosure, change a reviewed input and remove a referenced record. Inspect leakage, mismatch handling and restoration time independently.

## Requirement references

Read `GKOS-DISCLOSURE-001` · `GKOS-AUTHUSE-002` · `GKOS-AUTHUSE-006` in the [published registry](https://github.com/Odenknight/gkos-standard/blob/v0.82.1/requirements/REGISTRY.md). These anchors identify relevant controls. The exercise is a local proposal.

## Graphics

![Confidentiality, integrity and availability — crosswalk](crosswalk.png)
