# GKX-HTML-1 development fixtures

Each row pairs two encodings of one record. The Markdown header supplies
the expected typed object. Both HTML records must pass the existing
front-matter schema and match every field.

| Markdown | HTML | Expected identity and coverage |
| --- | --- | --- |
| [Inspection](inspection.md) | [Inspection](inspection.html) | Preserve UUIDv7, nested extension, ordered strings, Unicode, escaped closing tag, integer, boolean and null. GKOS-IDENTITY-004 applies. |
| [Legacy](legacy.md) | [Legacy](legacy.html) | Preserve UUIDv4 with minimal fields under GKOS-IDENTITY-002 and GKOS-IDENTITY-003. |

The [tests](../../../conformance/runner/test/gkx-html.test.mjs) mutate the
inspection document to exercise the [proposed rules](../../../standard/annexes/GKX_HTML_Binding.md)
and append invalid UTF-8 to the legacy document. The identity references
give context under GKOS-CONFORMANCE-003. These checks exercise extraction
and parity only. They cannot qualify authoring, authority or a GKOS profile.

From `conformance/runner`, run `npm ci` and then
`node --test test/gkx-html.test.mjs`. The full `npm test` includes this suite.
Use the extractor with a byte buffer from a complete document.

```js
import { readFileSync } from "node:fs";
import { extractGkxHtml } from "./gkx-html.mjs";

const record = extractGkxHtml(readFileSync("../../fixtures/development/gkx-html/inspection.html"));
console.log(record.uid);
```
