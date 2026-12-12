import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import YAML from "yaml";
import { extractGkxHtml } from "../gkx-html.mjs";

function fixture(name) {
  return readFileSync(new URL("../../../fixtures/development/gkx-html/" + name, import.meta.url));
}

function readMarkdown(markdown) {
  const header = /^---\n([\s\S]*?)\n---\n/.exec(markdown.replaceAll("\r\n", "\n"))[1];
  return YAML.parse(header);
}

function asHtml(record) {
  const data = JSON.stringify(record).replaceAll("<", "\\u003c");
  return Buffer.from('<!doctype html><html><head><title>Fixture</title>' +
    '<script id="gkx-frontmatter" type="application/json">' + data +
    '</script></head><body></body></html>');
}

function asMarkdown(record) {
  return "---\n" + YAML.stringify(record) + "---\n\nFixture body\n";
}

for (const name of ["inspection", "legacy"]) {
  test("GKX HTML metadata matches Markdown for " + name, () => {
    const expected = readMarkdown(fixture(name + ".md").toString("utf8"));
    assert.deepStrictEqual(extractGkxHtml(fixture(name + ".html")), expected);
  });

  test("Markdown to HTML to Markdown metadata for " + name, () => {
    const original = readMarkdown(fixture(name + ".md").toString("utf8"));
    const extracted = extractGkxHtml(asHtml(original));
    assert.deepStrictEqual(readMarkdown(asMarkdown(extracted)), original);
  });

  test("HTML to Markdown to HTML metadata for " + name, () => {
    const original = extractGkxHtml(fixture(name + ".html"));
    const extracted = readMarkdown(asMarkdown(original));
    assert.deepStrictEqual(extractGkxHtml(asHtml(extracted)), original);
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

test("R27 applies only to the optional GKX-HTML-1 binding", () => {
  const url = new URL("../../../requirements/PROFILE_APPLICABILITY.json", import.meta.url);
  const mapping = JSON.parse(readFileSync(url, "utf8"));
  for (const id of ["GKOS-HTML-001", "GKOS-HTML-002"]) {
    assert.deepStrictEqual(mapping.requirements[id].profiles, ["GKX-HTML-1"]);
  }
  for (const profile of Object.values(mapping.profiles)) {
    assert.equal(profile.inherits.includes("GKX-HTML-1"), false);
  }
});
