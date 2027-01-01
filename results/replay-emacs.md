# History replay: emacs

A: against today's corpus and lexer. B: against plumlang as it was on the last day the version was current (just before the next grammar version; today for the latest).

| version | date | subject | A agreement | A tokens | B agreement | B tokens | B files |
|---|---|---|---|---|---|---|---|
| 19294fdc | 2026-12-13 | plum-mode 1.0.0: major modes for Plumlang | 98.17% | 8807 | 97.89% | 1567 | 323 |
| 4cede324 | 2026-12-13 | Reword a docstring for checkdoc in Emacs 29 and 30 | 98.17% | 8807 | 97.79% | 1685 | 349 |
| 4c71ec1b | 2026-12-13 | Raw strings, one-line match arms and nested format | 98.19% | 8585 | 97.90% | 1646 | 358 |
| 69e771cc | 2026-12-13 | step after a range, and throw used as a value (plu | 98.19% | 8585 | 97.91% | 1769 | 391 |
| cee7bd0a | 2026-12-13 | Tuples (plumlang 2.4) (#3) | 98.19% | 8581 | 98.11% | 3667 | 562 |
| 30207c7a | 2027-01-01 | Interpolations are code, and an unclosed string en | 100.00% | 12 | 99.99% | 12 | 562 |

## Disagreement patterns in view B, with lifetimes

| pattern | first seen | last seen | fixed by | max tokens | example |
|---|---|---|---|---|---|
| IDENT plain->string | 19294fdc 2026-12-13 | 30207c7a | open | 1848 | `bench/dispatch.plum:37: drop("{tally.count} {tally.total:.1}")` |
| DOT plain->string | 19294fdc 2026-12-13 | 30207c7a | open | 499 | `bench/dispatch.plum:37: drop("{tally.count} {tally.total:.1}")` |
| LPAREN plain->string | 19294fdc 2026-12-13 | 30207c7a | open | 304 | `bench/net/idle.plum:39: drop("{count} connections open and idle after {time.clock() - star` |
| RPAREN plain->string | 19294fdc 2026-12-13 | 30207c7a | open | 304 | `bench/net/idle.plum:39: drop("{count} connections open and idle after {time.clock() - star` |
| INT number->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 186 | `bench/jsondoc.plum:11: records.push({"id": i, "name": "user{i}", "active": i % 3 == 0, "sc` |
| SELF keyword->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 115 | `examples/bank.plum:22: throw InsufficientFunds("{self.owner} is short", amount - self.bala` |
| LBRACKET plain->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 62 | `bench/net/http_server.plum:6: app.get("/hello/:name", (req) => http.text("Hello, {req.para` |
| RBRACKET plain->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 62 | `bench/net/http_server.plum:6: app.get("/hello/:name", (req) => http.text("Hello, {req.para` |
| COMMA plain->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 45 | `examples/http/rest_api.plum:21: plant store = Store(fs.temp_dir() + "/plum-notes-{math.ran` |
| FLOAT number->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 41 | `tests/lang/control/number_conditions.plum:27: drop("[{floats(1.0 / 0.0, 1.0 / 0.0)}]")` |
| PERCENT plain->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 23 | `bench/jsondoc.plum:11: records.push({"id": i, "name": "user{i}", "active": i % 3 == 0, "sc` |
| QUESTION_QUESTION plain->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 22 | `examples/echo.plum:12: conn.write("{(line ?? "").upper()}\n")` |
| PLUS plain->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 21 | `tests/highlight/sample.plum:29: plant greeting = "Hello, {name}! 2 + 2 = {2 + 2}"` |
| MINUS plain->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 21 | `bench/net/idle.plum:39: drop("{count} connections open and idle after {time.clock() - star` |
| LBRACE plain->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 17 | `examples/config/settings.plum:140: throw ConfigError("has {count} {if count == 1 { "proble` |
| RBRACE plain->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 17 | `examples/config/settings.plum:140: throw ConfigError("has {count} {if count == 1 { "proble` |
| STRING string->plain | 4cede324 2026-12-13 | 4cede324 | 4c71ec1b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 17 | `tests/highlight/sample.plum:43: plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment"` |
| COLON plain->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 15 | `tests/highlight/sample.plum:31: plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{` |
| STAR plain->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 13 | `bench/net/idle.plum:45: drop("a new connection while they idle: {(time.clock() - t0) * 100` |
| EQ_EQ plain->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 13 | `examples/config/settings.plum:140: throw ConfigError("has {count} {if count == 1 { "proble` |
| SLASH_SLASH plain->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 7 | `tests/lang/trees/operators.plum:48: branch to_str() -> str => "${self.cents // 100}.{self.` |
| IF keyword->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 5 | `examples/config/settings.plum:140: throw ConfigError("has {count} {if count == 1 { "proble` |
| ELSE keyword->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 5 | `examples/config/settings.plum:140: throw ConfigError("has {count} {if count == 1 { "proble` |
| SLASH plain->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 4 | `tests/lang/control/number_conditions.plum:27: drop("[{floats(1.0 / 0.0, 1.0 / 0.0)}]")` |
| DOT_DOT plain->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 4 | `src/stdlib/plum/plum_orchard.plum:103: branch index_path(name: str) -> str => "index/{name` |
| DOT plain->number | 69e771cc 2026-12-13 | 69e771cc | cee7bd0a 2026-12-13 Tuples (plumlang 2.4) (#3) | 4 | `tests/lang/parser/tuples.plum:8: drop(pair.0, pair?.1, nested.0.1)` |
| PLANT keyword->string | 4cede324 2026-12-13 | 4cede324 | 4c71ec1b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 3 | `tests/highlight/sample.plum:45: plant doc = r"""{"name": "plum", "path": "C:\plum\"}"""` |
| EQ plain->string | 4cede324 2026-12-13 | 4cede324 | 4c71ec1b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 3 | `tests/highlight/sample.plum:45: plant doc = r"""{"name": "plum", "path": "C:\plum\"}"""` |
| QUESTION_DOT plain->string | cee7bd0a 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 3 | `tests/lang/sqlite/sqlite.plum:48: drop("{null_price == none} {null_price?.is_null()}")` |
| FAT_ARROW plain->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 2 | `tests/lang/closures/recursion.plum:7: drop(type_of(outer), "{(x: int) => x}")` |
| NONE keyword->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 2 | `tests/lang/runtime/text.plum:5: drop("{"abcdef":.3}/{"hé":>4}/{good}/{none}")` |
| GREATER plain->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 1 | `examples/garden/main.plum:17: drop("{plants.season_name(season)}: {if len(names) > 0 { nam` |
| ROOT keyword->plain | 19294fdc 2026-12-13 | 30207c7a | open | 1 | `tests/lang/lexer/keywords.plum:2: plant root branch tree trait kind seed` |
| TREE keyword->plain | 19294fdc 2026-12-13 | 30207c7a | open | 1 | `tests/lang/lexer/keywords.plum:2: plant root branch tree trait kind seed` |
| TRAIT keyword->plain | 19294fdc 2026-12-13 | 30207c7a | open | 1 | `tests/lang/lexer/keywords.plum:2: plant root branch tree trait kind seed` |
| SEED keyword->plain | 19294fdc 2026-12-13 | 30207c7a | open | 1 | `tests/lang/lexer/keywords.plum:2: plant root branch tree trait kind seed` |
| BAD keyword->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 1 | `tests/lang/memory/moves.plum:241: drop("{n} {big} {ok} {bad} {0} {-5} {said("a")} {Loud("b` |
| GOOD keyword->string | 19294fdc 2026-12-13 | cee7bd0a | 30207c7a 2027-01-01 Interpolations are code, and an unclosed string ends with it | 1 | `tests/lang/runtime/text.plum:5: drop("{"abcdef":.3}/{"hé":>4}/{good}/{none}")` |
| STRING string->number | 4cede324 2026-12-13 | 4cede324 | 4c71ec1b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/lang/strings/raw.plum:3: drop(r"\d+\.\d*{2,3}")` |
