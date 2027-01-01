// Sublime backend: prints, per file, one JSON line {"file", "spans": [[byteStart, byteEnd, "scope ..."]]}.
// Usage: sublime-hl SYNTAX.sublime-syntax < paths.txt
use std::io::{self, BufRead, Write};
use syntect::parsing::{ParseState, ScopeStack, SyntaxDefinition, SyntaxSetBuilder};

fn main() {
    let path = std::env::args().nth(1).expect("usage: sublime-hl SYNTAX");
    let text = std::fs::read_to_string(&path).unwrap();
    let def = SyntaxDefinition::load_from_str(&text, true, None).expect("syntax failed to load");
    let mut b = SyntaxSetBuilder::new();
    b.add(def);
    let ss = b.build();
    let syntax = &ss.syntaxes()[0];
    let out = io::stdout();
    let mut out = out.lock();
    for file in io::stdin().lock().lines() {
        let file = file.unwrap();
        if file.is_empty() { continue; }
        let src = match std::fs::read_to_string(&file) { Ok(s) => s, Err(_) => continue };
        let mut state = ParseState::new(syntax);
        let mut stack = ScopeStack::new();
        let mut spans: Vec<serde_json::Value> = Vec::new();
        let mut base = 0usize;
        for line in src.split_inclusive('\n') {
            let ops = state.parse_line(line, &ss).expect("parse failed");
            let mut last = 0usize;
            for (pos, op) in ops {
                if pos > last {
                    let scopes: Vec<String> = stack.as_slice().iter().map(|s| s.build_string()).collect();
                    spans.push(serde_json::json!([base + last, base + pos, scopes.join(" ")]));
                    last = pos;
                }
                stack.apply(&op).unwrap();
            }
            if line.len() > last {
                let scopes: Vec<String> = stack.as_slice().iter().map(|s| s.build_string()).collect();
                spans.push(serde_json::json!([base + last, base + line.len(), scopes.join(" ")]));
            }
            base += line.len();
        }
        writeln!(out, "{}", serde_json::json!({"file": file, "spans": spans})).unwrap();
    }
}
