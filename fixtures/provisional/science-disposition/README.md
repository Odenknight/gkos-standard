# LDD scientific disposition examples

These public teaching fixtures use synthetic identifiers, dates, evidence aliases and assessments inspired by Linear Displacement Drive (LDD) research. They contain no laboratory evidence. They exercise [a proposed SRTP extension](../../../docs/proposals/SRTP_SCIENTIFIC_DISPOSITIONS_DRAFT.md). They are outside the existing 22-trace manifest and make no qualification claim.

## Read the examples

| Record | What happened | What a later agent should do |
| --- | --- | --- |
| [Bulk](bulk.json) | The run succeeded and contradicted a proposed advantage for qualifying pulses. | Retain the bounded negative finding. |
| [Power](power.json) | The very same run measured no generator power. | Request a source model before drawing a power conclusion. |
| [Peak](peak.json) | The sampled stress trend was usable within the grid. | Repeat with independent refinement before generalizing. |
| [Curvature](curvature.json) | That run used a frozen quantity to address a dynamic question. | Repair the diagnostic while retaining the separate peak result. |
| [Calibration](calibration.json) | A process finished normally and missed its acceptance tolerance. | Preserve that attempt and assess the repair separately. |
| [Alternative](alternative.json) | A synthetic plateau appeared as expected, but a separate control traced it to clipping. | Preserve the observed shape and investigate physical saturation separately. |
| [Memory](memory.json) | Allocation telemetry identifies an exhausted limit. | Review the resource request. |
| [Initialization](initialization.json) | A launched run rejected its mesh before measurement. | Correct the configuration. |
| [Unknown](unknown.json) | A process stopped without an established reason. | Collect diagnostics before attributing a cause. |

The legacy outcome is retained. Inspect the extension for the actual proposition and the direction of evidence. A recommendation grants no authority to launch.

## Reproduce

From the repository root with Node 22 or 24 and the locked dependencies:

~~~sh
cd conformance/runner
npm ci
node --test test/srtp-disposition.test.mjs
npm test
~~~

The [test file](../../../conformance/runner/test/srtp-disposition.test.mjs) runs with the ordinary test suite. The tests cover nine records, fourteen invalid mutations, and eight comparison and binding checks. Two particularly important mutations pass local shape and field checks. A nonexistent report fails the separate binding check. Rewording an observation into a universal fuel claim differs from the independently supplied reference and requires review. Even harmless revisions require review in this conservative demonstration.

The last case intentionally supplies the same scientifically false text on both sides. Equality cannot discover a shared error. A passing test there documents a known limitation. The graph example borrows only synthetic identities and links from SRTP-P01. Run the base trace checks before binding a record. The extra checker neither authenticates its comparison copy nor parses prose. No existing graph or release verdict is changed.
