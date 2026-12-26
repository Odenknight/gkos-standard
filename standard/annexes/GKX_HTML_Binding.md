# GKX 2.0 HTML front matter

**GKX-HTML-1 · Optional normative Layer 2 binding.** The Founder and Initial
Editor adopted this binding for v0.83 development under
[R27](../../decisions/R27_GKX_HTML_1_Development_Decision_Record.md).
Producers and consumers claiming GKX-HTML-1 MUST follow GKOS-HTML-001
for their operation. Paired renderings also MUST meet GKOS-HTML-002.
Published v0.82.1 claims remain governed by the
[claims policy](../../conformance/CLAIMS_POLICY.md).

## GKOS-HTML-001 — Encoding and extraction

1. A producer MUST emit a complete UTF-8 HTML document with explicit
   `<head>` and `</head>` tags. A consumer MUST decode UTF-8 strictly and
   use the [HTML document parser](https://html.spec.whatwg.org/multipage/parsing.html)
   with scripting disabled. It MUST use the original document before any
   script execution or fragment swaps. Duplicate attribute parse errors
   anywhere in the document invalidate the binding.
2. Exactly one parsed element in the document, including template contents,
   MUST have the case-sensitive unprefixed ID `gkx-frontmatter`.
   It MUST be an inline HTML script directly under the document head,
   with both script tags physically inside the explicit head tags,
   exact type `application/json` and no `src`. A consumer MUST ignore
   unrelated metadata and MUST NOT fetch external data or merge fields.
   See [HTML data blocks](https://html.spec.whatwg.org/multipage/scripting.html#the-script-element).
3. The source text between the script tags MUST contain one strict
   [JSON](https://www.rfc-editor.org/rfc/rfc8259) object. Producers MUST
   escape every literal less-than sign as `\u003c` after JSON serialization.
   Consumers MUST reject literal less-than signs and repeated decoded member
   names at any depth. Numbers use finite IEEE 754 binary64 values with
   integral results restricted to the safe integer range ±(2^53 − 1).
   Encode precision-sensitive extension identifiers as strings at authoring.
4. The object MUST validate against the existing
   [GKX 2.0 schema](../../schemas/gkx-frontmatter-2.0.schema.json) and
   [shared definitions](../../schemas/gkx-common.defs.json) without
   coercion or default insertion. A failed check MUST fail extraction.
   Consumers MUST preserve extension fields. A standalone HTML fragment
   carries no binding claim.

## GKOS-HTML-002 — Paired representations

For a faithful rendering of one revision, producers MUST preserve the UID
and the entire typed front matter across Markdown and HTML. Compare decoded
objects without regard to member order, preserving array order and types.
If a YAML value cannot be represented faithfully, decline the paired claim.
A legacy UUIDv4 survives rendering under GKOS-IDENTITY-002 and -003.
New identity assignment is a separate operation under GKOS-IDENTITY-001.

Metadata equivalence alone establishes neither body fidelity nor permission.
Preserve provenance for derivatives, verify file digests against their own
bytes and apply [canonical serialization](../../requirements/REGISTRY.md)
where GKOS-CANON-001 and -007 apply. Everyone receiving the HTML can read
the metadata. Apply disclosure policy before delivery. Treat a redacted view
as a distinct projection and observe GKOS-PROFILE-007 for viewer claims.

## Development evidence

See the [paired fixture inventory](../../fixtures/development/gkx-html/README.md)
and [reference extractor](../../conformance/runner/gkx-html.mjs).
Report the binding identifier, operation, schema and tested revision.
See the [applicability mapping](../../requirements/PROFILE_APPLICABILITY.md).
The binding alone establishes no GKOS profile qualification.
