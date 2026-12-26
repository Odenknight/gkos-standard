import { readFileSync } from "node:fs";
import Ajv2020 from "ajv/dist/2020.js";
import { visit } from "jsonc-parser";
import { parse } from "parse5";

function schema(name) {
  return JSON.parse(readFileSync(new URL("../../schemas/" + name, import.meta.url), "utf8"));
}

const ajv = new Ajv2020({ strict: false, ownProperties: true });
ajv.addSchema(schema("gkx-common.defs.json"));
const validate = ajv.compile(schema("gkx-frontmatter-2.0.schema.json"));

function readRecord(text) {
  if (text.includes("<")) throw new Error("Escape literal < in GKX JSON");
  const record = JSON.parse(text);
  // JSON.parse checks syntax but keeps only the last value of repeated keys.
  const scopes = [];
  visit(text, {
    onObjectBegin() { scopes.push(new Set()); },
    onObjectProperty(name) {
      const keys = scopes.at(-1);
      if (keys.has(name)) throw new Error("Duplicate GKX JSON key");
      keys.add(name);
    },
    onObjectEnd() { scopes.pop(); },
    onLiteralValue(value) {
      if (typeof value === "number" && (!Number.isFinite(value) ||
          (Number.isInteger(value) && !Number.isSafeInteger(value)))) {
        throw new Error("Number outside GKX HTML interchange range");
      }
    },
    onError() { throw new Error("Invalid GKX JSON"); }
  });
  if (!validate(record)) throw new Error("Invalid GKX 2.0 front matter");
  return record;
}

function attribute(node, name) {
  return node.attrs?.find(attr => !attr.prefix && attr.name === name)?.value;
}

export function extractGkxHtml(bytes) {
  const html = new TextDecoder("utf-8", { fatal: true }).decode(bytes);
  const document = parse(html, {
    scriptingEnabled: false,
    sourceCodeLocationInfo: true,
    onParseError(error) {
      if (error.code === "duplicate-attribute") throw new Error("Duplicate HTML attribute");
    }
  });
  const root = document.childNodes.find(node => node.tagName === "html");
  const head = root.childNodes.find(node => node.tagName === "head");
  const location = head.sourceCodeLocation;
  if (!location?.startTag || !location.endTag) throw new Error("Explicit head required");

  const pending = [root];
  let block;
  while (pending.length) {
    const node = pending.pop();
    if (node.content) pending.push(node.content);
    for (const child of node.childNodes ?? []) pending.push(child);
    if (attribute(node, "id") !== "gkx-frontmatter") continue;
    if (block) throw new Error("Duplicate GKX block");
    block = node;
  }
  const source = block?.sourceCodeLocation;
  if (block?.parentNode !== head || block.tagName !== "script" ||
      attribute(block, "type") !== "application/json" || attribute(block, "src") !== undefined ||
      !source?.endTag || source.startOffset < location.startTag.endOffset ||
      source.endOffset > location.endTag.startOffset) {
    throw new Error("Expected inline GKX JSON script inside head");
  }
  return readRecord(html.slice(source.startTag.endOffset, source.endTag.startOffset));
}
