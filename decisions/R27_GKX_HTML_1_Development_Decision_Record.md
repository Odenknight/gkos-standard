# R27 — GKX-HTML-1

Status: Accepted

**Decision date** 2026-12-12 · **Authority** Shaun “Oden” Marshall,
Founder and Initial Editor · **Class** Normative-compatible, optional Layer 2 binding.

The editor explicitly directed formal adoption of GKX-HTML-1 for GKX
front matter in HTML after reviewing the proposed binding and Central Mind
migration recommendation. Codex recorded the disposition in PR #89.
Under [governance](../GOVERNANCE.md) and [R25](R25_V083_Development_Line_Development_Decision_Record.md)
this accepts the binding on the v0.83 development line. Publication requires
a separate release decision. The published baseline remains v0.82.1.

## Decision and scope

Adopt the [binding](../standard/annexes/GKX_HTML_Binding.md), allocate
GKOS-HTML-001 for encoding and extraction and GKOS-HTML-002 for paired
representation fidelity. Apply these only when the corresponding operation
is claimed. Register them as accepted unpublished allocations and map
the [development cases](../fixtures/development/gkx-html/README.md).
Retain GKX 2.0 and its existing schema. A schema checks the decoded object.
The binding also determines where to find it and when extraction fails.

A single JSON data block preserves typed extensions and avoids competing
metadata sources. An ordinary HTML page or htmx fragment requires no GKX
support. The binding grants no authority and creates no new qualification
tier. Disclose metadata only to the intended audience. Verify body integrity,
source lineage and eligibility separately. A rendering cannot authorize use.

## Review, limitations and rollback

Advisory, self-attested technical review by Codex covered the existing
schema, parser, identity rules, compatibility and disclosure. At
`66bfe32b78729603600a4c5c295647b00d864488` the local Node 24 suite passed
441 tests including 24 HTML checks. Two synthetic Central checks passed.
The pinned Engine comparison and independent parser parity remain open.
An existing historical review link failed CI. Verify the final branch and
record exceptions before release. The editor authors the standard and
sponsors related implementations. The drafting agent also wrote the tests.
These results establish neither independent certification nor consensus.

Existing Markdown inputs require no migration. Keep historical Engine
projections and evidence reproducible. A consumer migrating to GKX 2.0
must map semantics explicitly. Roll back by disabling HTML intake and
retaining original documents. A superseding decision must preserve the
allocated IDs, record history and all prior release evidence.
