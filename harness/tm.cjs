// TextMate backend: tokenizes files with vscode-textmate and prints, per file, one JSON line
// {"file": path, "spans": [[byteStart, byteEnd, "scope scope ..."], ...]}.
// Usage: node tm.cjs GRAMMAR.json < paths.txt
const fs = require("fs");
const path = require("path");
const vsctm = require("vscode-textmate");
const oniguruma = require("vscode-oniguruma");

const grammarPath = process.argv[2];
const wasm = fs.readFileSync(path.join(__dirname, "node_modules/vscode-oniguruma/release/onig.wasm")).buffer;

async function main() {
  await oniguruma.loadWASM(wasm);
  const registry = new vsctm.Registry({
    onigLib: Promise.resolve({
      createOnigScanner: (p) => new oniguruma.OnigScanner(p),
      createOnigString: (s) => new oniguruma.OnigString(s),
    }),
    loadGrammar: async () => {
      const raw = fs.readFileSync(grammarPath, "utf8");
      return vsctm.parseRawGrammar(raw, grammarPath);
    },
  });
  const scopeName = JSON.parse(fs.readFileSync(grammarPath, "utf8")).scopeName;
  const grammar = await registry.loadGrammar(scopeName);
  const files = fs.readFileSync(0, "utf8").split("\n").filter(Boolean);
  for (const file of files) {
    const text = fs.readFileSync(file, "utf8");
    const lines = text.split("\n");
    let stack = vsctm.INITIAL;
    let base = 0;
    const spans = [];
    for (const line of lines) {
      const r = grammar.tokenizeLine(line, stack);
      for (const t of r.tokens) {
        const s = base + Buffer.byteLength(line.slice(0, t.startIndex));
        const e = base + Buffer.byteLength(line.slice(0, Math.min(t.endIndex, line.length)));
        if (e > s) spans.push([s, e, t.scopes.join(" ")]);
      }
      stack = r.ruleStack;
      base += Buffer.byteLength(line) + 1;
    }
    process.stdout.write(JSON.stringify({ file, spans }) + "\n");
  }
}
main().catch((e) => { console.error(e); process.exit(1); });
