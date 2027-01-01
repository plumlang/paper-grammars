// highlight.js backend: prints, per file, one JSON line {"file", "spans": [[byteStart, byteEnd, "scope ..."]]}.
// Usage: node hljs.mjs LANGUAGE.js < paths.txt   (the language file is an ES module, copied to .mjs)
import fs from "fs";
import path from "path";
import { createRequire } from "module";
const require = createRequire(import.meta.url);
const hljs = require("highlight.js/lib/core");

let lang = process.argv[2];
if (!lang.endsWith(".mjs")) {
  // an ES module needs the .mjs extension here; copy it into the harness's build folder,
  // never next to the original
  const dir = path.join(path.dirname(new URL(import.meta.url).pathname), "..", "build", "hljs");
  fs.mkdirSync(dir, { recursive: true });
  const copy = path.join(dir, `plum-${process.pid}.mjs`);
  fs.copyFileSync(lang, copy);
  lang = copy;
}
const mod = await import(path.resolve(lang));
hljs.registerLanguage("plum", mod.default);

function walk(node, scopes, out, state) {
  for (const child of node.children) {
    if (typeof child === "string") {
      const n = Buffer.byteLength(child);
      if (n) out.push([state.pos, state.pos + n, scopes.join(" ")]);
      state.pos += n;
    } else {
      const s = child.scope || child.kind || "";
      walk(child, s ? [...scopes, s] : scopes, out, state);
    }
  }
}

const files = fs.readFileSync(0, "utf8").split("\n").filter(Boolean);
for (const file of files) {
  const text = fs.readFileSync(file, "utf8");
  const r = hljs.highlight(text, { language: "plum", ignoreIllegals: true });
  const spans = [];
  walk(r._emitter.rootNode, [], spans, { pos: 0 });
  process.stdout.write(JSON.stringify({ file, spans }) + "\n");
}
