import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import YAML from "yaml";
import { extractGkxHtml } from "../gkx-html.mjs";

function fixture(name) {
  return readFileSync(new URL("../../../fixtures/development/gkx-html/" + name, import.meta.url));
}

for (const name of ["inspection", "legacy"]) {
  test("GKX HTML metadata matches Markdown for " + name, () => {
    const markdown = fixture(name + ".md").toString("utf8").replaceAll("\r\n", "\n");
    const header = /^---\n([\s\S]*?)\n---\n/.exec(markdown)[1];
    assert.deepStrictEqual(extractGkxHtml(fixture(name + ".html")), YAML.parse(header));
  });
}

const html = fixture("inspection.html").toString("utf8");
const script = html.slice(html.indexOf("<script"), html.indexOf("</script>") + 9);
const extract = source => extractGkxHtml(Buffer.from(source));

test("unrelated JSON and comments have no effect", () => {
  const extra = '<script type="application/ld+json">{}</script><!--' + script + '-->';
  assert.deepStrictEqual(extract(html.replace("<head>", "<head>" + extra)), extract(html));
});

for (const [name, source, error] of [
  ["missing", html.replace(script, ""), /inline/],
  ["body only", html.replace(script, "").replace("<body>", "<body>" + script), /inline/],
  ["after head", html.replace(script, "").replace("</head>", "</head>" + script), /inline/],
  ["implied head", html.replace("<head>", ""), /Explicit/],
  ["duplicate", html.replace(script, script + script), /Duplicate GKX block/],
  ["template collision", html.replace("<body>", "<body><template>" + script + "</template>"), /Duplicate GKX block/],
  ["duplicate attribute", html.replace("<script", '<script id="other"'), /Duplicate HTML/],
  ["external", html.replace("<script", '<script src="record.json"'), /inline/],
  ["wrong type", html.replace("application/json", "application/ld+json"), /inline/],
  ["invalid JSON", html.replace('"2.0"', "undefined"), SyntaxError],
  ["duplicate nested key", html.replace('"count": 2', '"count": 2, "co\\u0075nt": 3'), /Duplicate GKX JSON/],
  ["literal less than", html.replace("café", "a<b"), /Escape/],
  ["unsafe integer", html.replace('"count": 2', '"count": 9007199254740993'), /range/],
  ["numeric version", html.replace('"2.0"', "2.0"), /front matter/],
  ["invalid state", html.replace('"inferred"', '"unknown-state"'), /front matter/],
  ["missing uid", html.replace('"uid"', '"other"'), /front matter/]
]) {
  test("GKX HTML rejects " + name, () => assert.throws(() => extract(source), error));
}

test("GKX HTML rejects malformed UTF-8", () => {
  assert.throws(() => extractGkxHtml(Buffer.concat([fixture("legacy.html"), Buffer.of(255)])), TypeError);
});
