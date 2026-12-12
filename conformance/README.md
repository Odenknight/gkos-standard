# GKOS conformance

Publication classification: **developmental specification (public working draft)**.
The existing project name, acronym GKOS, titles and identifiers are retained.
This classification establishes no consensus or certification standing. See the
[conformance-claims policy](CLAIMS_POLICY.md).

See the R27 optional [GKX HTML development fixtures](../fixtures/development/gkx-html/README.md) for Markdown and HTML metadata parity checks.

GKOS defines cumulative GCP-1 through GCP-7 responsibilities plus an
independent Viewer/Projection Profile. GKOS Core requires GCP-1 through GCP-5;
GKOS Advanced requires GCP-1 through GCP-7. A named GCP-6 Context-Only
Extension is read-only and grants no consequential-action authority. A higher
profile inherits all applicable lower requirements.

Claims must include a machine-readable manifest
(`../schemas/conformance-manifest.schema.json`), human-readable report,
GKOS edition and test versions, evidence, limitations, and exceptions.
Self-attested and independently verified claims must be distinguished. Every
claim is exact-bound to its dated GKOS edition, GKX version, implementation,
fixture suite, evidence, exceptions, and assessment type under R16.

The repository retains provisional prose requirements
(`provisional-requirements/`) plus the first executable slice of the GKOS-TS
suite. `runner/` is an
adapter-neutral runner that executes `../fixtures/fixtures.manifest.json`
against any implementation exposing the small adapter contract documented in
`runner/run.mjs`, and emits a schema-valid conformance claim. An informative
gkos-engine adapter is included. The executable suite remains incomplete:
catalog 0.2.0 covers GCP-1/GCP-3 classes only. The
[historical divergence register](../fixtures/archive/DIVERGENCES.md) preserves
the July 22, 2026 findings against Engine 1.0.5; it does not assert that those
findings remain present in current implementations. Record newly reproduced
divergences in current issues and implementation reports with exact versions,
expected and observed behavior, evidence, and disposition. Link historical
entries where relevant without rewriting their discovery baseline.
Graph-level expectations (`graph_expect`) declared in the catalog are evaluated
by a deterministic Standard-owned evaluator over an adapter-neutral graph
observation. An adapter that omits that observation still reports the affected
fixtures as `UNEVALUATED`, emits no profile claim, and exits non-zero; malformed
or contradictory observations fail. The runner binds every observation identity
to Standard-parsed fixture frontmatter and the adapter's projected identity.
UID resolution requires an exact `target_ref`/`target_uid` match; basename
resolution requires the actual paired fixture basename and UID. Executing the
starter slice demonstrates the mechanism only: catalog 0.2.0 still declares no
complete qualifying profile.

The repository-owned conformance workflow runs the locked runner suite as a
blocking matrix on Linux and Windows with Node 22 and Node 24. Node 23 is a
separate informative compatibility lane and cannot substitute for any blocking
matrix cell.

The permanent requirement allocations are published in
[`../requirements/REGISTRY.md`](../requirements/REGISTRY.md). Fixtures cite
those GKOS IDs, while implementation observations remain in non-normative
adapter maps such as
[`adapters/gkos-engine.requirements.json`](adapters/gkos-engine.requirements.json).
v0.80 added R16 behavior requirements and initial Layer-6/Layer-7 schemas. The
missing fixtures remain missing. The current edition, GKOS-2026-09-24 v0.82.1,
is a documentation patch on the v0.82 technical baseline. Its normative
population is unchanged from v0.81: 62 permanent requirements and 28 gate codes.
No published edition creates a qualifying profile.

## Executable v0.80 evidence foundation

The runner includes a reference Layer-6 phase split, canonical CBOR
verifier, declared diagnostic-JSON rendering/parser, clean-process replay test,
machine-readable applicability and evidence vocabularies, and registry lint.
The preserved replay result is in
[`evidence/gcp6-replay-v0.1/`](evidence/gcp6-replay-v0.1/). It reports
`mechanism_demonstrated` with no qualifying profiles or tier claim.

Registry integrity is a required runner test. The current predicate-twin corpus
covers all 28 registered stable gate codes, and
`npm run lint:mutation-coverage` enforces that coverage. This is mechanism-level
mutation evidence, not cumulative profile qualification.

## Provisional SRTP graph runner

`runner/srtp-graph.mjs` evaluates the separate `SRTP-DRAFT-0.1` graph fixtures
under `../fixtures/provisional/science/`. It materializes fixture overlays,
validates the provisional scientific trace schemas, tests version coordinates,
and executes cross-record checks. Its report always contains
`profiles_claimed: []`; even an all-PASS run is draft-suite evidence, not a
GKOS conformance or scientific-validity claim.

```sh
cd conformance/runner
npm run srtp:draft
```

## Current qualification boundary

The Viewer/Projection Profile is separate from the cumulative GCP tiers, but
still requires the claim manifest, report, and evidence described above.
Read-only display behavior alone does not establish a qualified profile.
The [September 12 clarification](../docs/decisions/2026-09-12-implementation-independence.md)
explains implementation independence and historical-record preservation.

- Fixture catalog 0.2.0 declares no complete qualifying profile. A run therefore
  emits an empty `profiles_claimed` array even when every executable slice passes.
- The declared GCP3-C01 and GCP3-L01 graph expectations are executable, but the
  starter catalog remains incomplete and cannot support external GCP-3 qualification.
- PASS, FAIL, PARTIAL, and UNEVALUATED are distinct report states; PARTIAL and
  UNEVALUATED are not profile passes. The starter runner currently emits
  per-fixture PASS, FAIL, KNOWN-DIVERGENCE, SKIP, or UNEVALUATED.
- No current implementation has satisfied the v1.0 second-independent-implementation gate.
- GKOS-Engine-Lite cannot satisfy that gate because using the pinned Engine's deterministic execution path is its compatibility contract.
- A claim does not carry forward automatically to a later edition, including
  the current GKOS-2026-09-24 v0.82.1. Reassess against the exact requirement
  and fixture baseline of the edition you claim. Since v0.80, claims against
  v0.79 or earlier do not carry forward.

A future external run must pin the required GCP target, specification and fixture
commits, runner/adapter rule, candidate source, dependency lock, environment,
commands, and raw outputs before execution. See
[TECHNICAL_README.md](../TECHNICAL_README.md) and the
[2026-08-04 critique remediation](../docs/reviews/2026-08-04_CRITIQUE_ASSESSMENT_AND_REMEDIATION.md).

```sh
cd conformance/runner && npm ci
GKOS_ENGINE_DIST=/path/to/GKOS-Engine/dist/kosmos-core.mjs \
  node run.mjs --adapter ./adapters/gkos-engine.mjs --attested-by "Your Name"
```
