# History replay: textmate

A: against today's corpus and lexer. B: against plumlang as it was on the last day the version was current (just before the next grammar version; today for the latest).

| version | date | subject | A agreement | A tokens | B agreement | B tokens | B files |
|---|---|---|---|---|---|---|---|
| a63693e8 | 2026-08-30 | [MAIN]-[01]:releasing plum vscode extension | 71.76% | 37928 | — | — | — |
| c1487457 | 2026-09-03 | feat: add Plum v0.5 comment syntax and highlightin | 70.03% | 54458 | — | — | — |
| 78f9ce42 | 2026-09-03 | Refactor package.json and update syntax highlighti | 70.03% | 54458 | — | — | — |
| e6995dd7 | 2026-09-04 | (feat)-(02):add-variable-keywords | 75.37% | 29596 | — | — | — |
| 0eb5251a | 2026-09-10 | (feat)-(03): added func keyword branch | 77.84% | 23075 | — | — | — |
| 13c39b55 | 2026-10-11 | feat: change the comment syntac | 96.24% | 14457 | — | — | — |
| ee17223e | 2026-11-15 | Brand system on Elixpo Open Field, render pipeline | 96.24% | 14457 | 93.84% | 2767 | 283 |
| c92f5cd8 | 2026-11-24 | VS Code: a grammar for the current Plumlang syntax | 99.77% | 531 | 99.86% | 31 | 290 |
| 044bbe66 | 2026-11-24 | VS Code: block comments #[ ... ]# and doc comments | 99.78% | 500 | 99.95% | 53 | 349 |
| 8afb8e8e | 2026-12-13 | Raw strings, one-line match arms and nested format | 100.00% | 4 | 100.00% | 0 | 358 |
| 58402b2f | 2026-12-13 | VS Code: step after a range (plumlang 2.4) (#22) | 100.00% | 4 | 100.00% | 4 | 391 |
| 0a088553 | 2026-12-13 | VS Code: tuples (plumlang 2.4) (#23) | 100.00% | 1 | 100.00% | 1 | 562 |

## Disagreement patterns in view B, with lifetimes

| pattern | first seen | last seen | fixed by | max tokens | example |
|---|---|---|---|---|---|
| IDENT plain->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 663 | `bench/dispatch.plum:37: drop("{tally.count} {tally.total:.1}")` |
| GOOD keyword->plain | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 474 | `examples/echo.plum:21: while good {` |
| DOT plain->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 209 | `bench/dispatch.plum:37: drop("{tally.count} {tally.total:.1}")` |
| TREE keyword->plain | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 196 | `bench/cart.plum:9: tree Book : Item {` |
| SEED keyword->plain | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 131 | `bench/jsondoc.plum:4: seed json` |
| TRY keyword->plain | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 120 | `examples/bank.plum:48: try {` |
| LPAREN plain->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 106 | `bench/net/idle.plum:39: drop("{count} connections open and idle after {time.clock() - star` |
| RPAREN plain->string | ee17223e 2026-11-15 | 044bbe66 | 8afb8e8e 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 106 | `bench/net/idle.plum:39: drop("{count} connections open and idle after {time.clock() - star` |
| CATCH keyword->plain | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 103 | `examples/bank.plum:50: } catch e: InsufficientFunds {` |
| THROW keyword->plain | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 93 | `examples/bank.plum:14: throw ValueError("a deposit must be positive, not {amount}")` |
| TRAIT keyword->plain | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 71 | `bench/cart.plum:5: trait Item {` |
| SELF keyword->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 66 | `examples/bank.plum:22: throw InsufficientFunds("{self.owner} is short", amount - self.bala` |
| SPAWN keyword->plain | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 51 | `bench/net/idle.plum:23: spawn (() => {` |
| BAD keyword->plain | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 43 | `bench/jsondoc.plum:18: if r.get("active").bool() ?? bad {` |
| INT number->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 42 | `bench/jsondoc.plum:11: records.push({"id": i, "name": "user{i}", "active": i % 3 == 0, "sc` |
| STRING string->plain | ee17223e 2026-11-15 | 044bbe66 | 8afb8e8e 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 35 | `bench/net/http_server.plum:6: app.get("/hello/:name", (req) => http.text("Hello, {req.para` |
| MATCH keyword->plain | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 34 | `examples/garden/models/plant.plum:16: branch season_name(s: Season) -> str => match s {` |
| INT number->plain | ee17223e 2026-11-15 | 0a088553 | open | 32 | `tests/highlight/sample.plum:10: root LIMIT = 1_000` |
| KIND keyword->plain | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 28 | `examples/garden/models/plant.plum:2: kind Season { Spring, Summer, Autumn, Winter }` |
| QUESTION_QUESTION plain->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 18 | `examples/echo.plum:12: conn.write("{(line ?? "").upper()}\n")` |
| FORMAT_HEAD string->plain | 044bbe66 2026-11-24 | 044bbe66 | 8afb8e8e 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 18 | `tests/highlight/sample.plum:40: plant sized = "{name:<{width}}/{ratio:>{width}.{count + 2}` |
| FLOAT number->plain | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 16 | `tests/highlight/sample.plum:11: plant ratio: float = 2.5e-3` |
| LBRACKET plain->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 14 | `bench/net/http_server.plum:6: app.get("/hello/:name", (req) => http.text("Hello, {req.para` |
| RBRACKET plain->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 14 | `bench/net/http_server.plum:6: app.get("/hello/:name", (req) => http.text("Hello, {req.para` |
| FINALLY keyword->plain | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 11 | `tests/highlight/sample.plum:107: } finally {` |
| LBRACE plain->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 9 | `examples/config/settings.plum:140: throw ConfigError("has {count} {if count == 1 { "proble` |
| RBRACE plain->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 9 | `examples/config/settings.plum:140: throw ConfigError("has {count} {if count == 1 { "proble` |
| PERCENT plain->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 8 | `bench/jsondoc.plum:11: records.push({"id": i, "name": "user{i}", "active": i % 3 == 0, "sc` |
| BLOCK_COMMENT comment->plain | c92f5cd8 2026-11-24 | c92f5cd8 | 044bbe66 2026-11-24 VS Code: block comments #[ ... ]# and doc comments ## (pluml | 8 | `tests/highlight/sample.plum:5: #[ A block comment spans lines,` |
| WEAK keyword->plain | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 7 | `tests/highlight/sample.plum:68: parent: weak Node? = none` |
| IDENT plain->comment | c92f5cd8 2026-11-24 | c92f5cd8 | 044bbe66 2026-11-24 VS Code: block comments #[ ... ]# and doc comments ## (pluml | 6 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| STRING string->error | 044bbe66 2026-11-24 | 044bbe66 | 8afb8e8e 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 6 | `tests/highlight/sample.plum:43: plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment"` |
| STAR plain->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 5 | `bench/net/idle.plum:45: drop("a new connection while they idle: {(time.clock() - t0) * 100` |
| FORMAT string->plain | 044bbe66 2026-11-24 | 044bbe66 | 8afb8e8e 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 5 | `tests/highlight/sample.plum:40: plant sized = "{name:<{width}}/{ratio:>{width}.{count + 2}` |
| MINUS plain->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 4 | `bench/net/idle.plum:39: drop("{count} connections open and idle after {time.clock() - star` |
| IF keyword->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 4 | `examples/config/settings.plum:140: throw ConfigError("has {count} {if count == 1 { "proble` |
| EQ_EQ plain->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 4 | `examples/config/settings.plum:140: throw ConfigError("has {count} {if count == 1 { "proble` |
| ELSE keyword->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 4 | `examples/config/settings.plum:140: throw ConfigError("has {count} {if count == 1 { "proble` |
| COMMA plain->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 4 | `examples/http/rest_api.plum:21: plant store = Store(fs.temp_dir() + "/plum-notes-{math.ran` |
| STRING_HEAD string->plain | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 4 | `tests/highlight/sample.plum:27: plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{` |
| FLOAT number->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 4 | `tests/lang/runtime/error_format.plum:1: drop("{3.7:x}")` |
| DOT plain->number | 58402b2f 2026-12-13 | 58402b2f | 0a088553 2026-12-13 VS Code: tuples (plumlang 2.4) (#23) | 4 | `tests/lang/parser/tuples.plum:8: drop(pair.0, pair?.1, nested.0.1)` |
| IF keyword->plain | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 3 | `src/stdlib/plum/net_http.plum:185: if (headers.get("transfer-encoding") ?? "").lower().con` |
| PLUS plain->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 3 | `tests/highlight/sample.plum:25: plant greeting = "Hello, {name}! 2 + 2 = {2 + 2}"` |
| COLON plain->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 3 | `tests/highlight/sample.plum:27: plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{` |
| RETURN keyword->plain | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 3 | `tests/lang/closures/counters.plum:4: return () => {` |
| BLOCK_COMMENT comment->string | c92f5cd8 2026-11-24 | c92f5cd8 | 044bbe66 2026-11-24 VS Code: block comments #[ ... ]# and doc comments ## (pluml | 3 | `tests/highlight/sample.plum:5: #[ A block comment spans lines,` |
| BLOCK_COMMENT comment->keyword | c92f5cd8 2026-11-24 | c92f5cd8 | 044bbe66 2026-11-24 VS Code: block comments #[ ... ]# and doc comments ## (pluml | 3 | `tests/highlight/sample.plum:5: #[ A block comment spans lines,` |
| RPAREN plain->comment | c92f5cd8 2026-11-24 | c92f5cd8 | 044bbe66 2026-11-24 VS Code: block comments #[ ... ]# and doc comments ## (pluml | 3 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| INT number->comment | c92f5cd8 2026-11-24 | c92f5cd8 | 044bbe66 2026-11-24 VS Code: block comments #[ ... ]# and doc comments ## (pluml | 3 | `tests/lang/fmt/block_comments.plum:20: plant d = #[ inside ]# 4` |
| WHILE keyword->plain | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 2 | `tests/lang/http/bad_messages.plum:12: while (conn.read_line() ?? "") != "" {}` |
| IDENT plain->keyword | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 2 | `tests/lang/names/error_assign.plum:10: drop = 3` |
| STRING string->number | ee17223e 2026-11-15 | 044bbe66 | 8afb8e8e 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/lang/http/server_client.plum:14: app.get("/search", (req) => http.text("q={req.query` |
| LPAREN plain->comment | c92f5cd8 2026-11-24 | c92f5cd8 | 044bbe66 2026-11-24 VS Code: block comments #[ ... ]# and doc comments ## (pluml | 2 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| DOT plain->comment | c92f5cd8 2026-11-24 | c92f5cd8 | 044bbe66 2026-11-24 VS Code: block comments #[ ... ]# and doc comments ## (pluml | 2 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| FORMAT_HEAD string->number | 044bbe66 2026-11-24 | 044bbe66 | 8afb8e8e 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/lang/strings/error_format_nested.plum:5: drop("{1:5.2{w}}")` |
| GREATER plain->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 1 | `examples/garden/main.plum:17: drop("{plants.season_name(season)}: {if len(names) > 0 { nam` |
| DOT_DOT plain->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 1 | `src/stdlib/plum/plum_orchard.plum:103: branch index_path(name: str) -> str => "index/{name` |
| STRING string->keyword | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 1 | `src/stdlib/plum/plum_orchard.plum:230: "the versions are: {if have == "" { "none" } else {` |
| STRING_TAIL string->plain | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 1 | `tests/highlight/sample.plum:27: plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{` |
| FAT_ARROW plain->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 1 | `tests/lang/closures/recursion.plum:7: drop(type_of(outer), "{(x: int) => x}")` |
| GOOD keyword->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 1 | `tests/lang/runtime/text.plum:5: drop("{"abcdef":.3}/{"hé":>4}/{good}/{none}")` |
| NONE keyword->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 1 | `tests/lang/runtime/text.plum:5: drop("{"abcdef":.3}/{"hé":>4}/{good}/{none}")` |
| SLASH_SLASH plain->string | ee17223e 2026-11-15 | ee17223e | c92f5cd8 2026-11-24 VS Code: a grammar for the current Plumlang syntax, tested ( | 1 | `tests/lang/trees/operators.plum:48: branch to_str() -> str => "${self.cents // 100}.{self.` |
| COMMA plain->comment | c92f5cd8 2026-11-24 | c92f5cd8 | 044bbe66 2026-11-24 VS Code: block comments #[ ... ]# and doc comments ## (pluml | 1 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| FORMAT string->number | 044bbe66 2026-11-24 | 044bbe66 | 8afb8e8e 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/lang/strings/error_format_nested.plum:4: drop("{1:{fill}<5}")` |
