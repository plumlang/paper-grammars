# History replay: treesitter

A: against today's corpus and lexer. B: against plumlang as it was on the last day the version was current (just before the next grammar version; today for the latest).

| version | date | subject | A agreement | A tokens | B agreement | B tokens | B files |
|---|---|---|---|---|---|---|---|
| 24bd1998 | 2026-11-23 | Add the Plumlang grammar, external scanner and bin | 99.61% | 740 | 99.95% | 15 | 264 |
| 88533d38 | 2026-11-23 | Add queries, the test corpus and an examples parse | 99.59% | 746 | 99.95% | 15 | 269 |
| 6b300645 | 2026-11-24 | Version 1.0.0 (#5) | 99.59% | 746 | 99.81% | 49 | 290 |
| 5ffec10c | 2026-11-24 | Block comments #[ ... ]# and doc comments ## (plum | 99.61% | 712 | 99.97% | 15 | 323 |
| 78464442 | 2026-12-13 | Publish the Rust and Python bindings to crates.io  | 99.61% | 712 | 99.62% | 191 | 349 |
| 9042331b | 2026-12-13 | Raw strings, one-line match arms and nested format | 99.97% | 80 | 99.95% | 22 | 358 |
| 88e5aa95 | 2026-12-13 | throw as an expression and ranges with a step (plu | 99.98% | 69 | 99.96% | 24 | 391 |
| c244377e | 2026-12-13 | Tuples: types, values, numbered items, patterns (p | 99.99% | 31 | 99.97% | 31 | 561 |
| 7a39b712 | 2026-12-15 | Parse Plumlang 2.5: chains, while plant, open slic | 99.99% | 20 | 99.98% | 20 | 562 |

## Disagreement patterns in view B, with lifetimes

| pattern | first seen | last seen | fixed by | max tokens | example |
|---|---|---|---|---|---|
| INT number->plain | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 48 | `tests/highlight/sample.plum:51: plant math_ops = 1 + 2 - 3 * 4 / 5 // 6 % 7 ** 2` |
| IDENT plain->string | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 27 | `tests/highlight/sample.plum:40: plant sized = "{name:<{width}}/{ratio:>{width}.{count + 2}` |
| STRING string->plain | 78464442 2026-12-13 | c244377e | 7a39b712 2026-12-15 Parse Plumlang 2.5: chains, while plant, open slices, Channe | 21 | `tests/highlight/sample.plum:43: plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment"` |
| PLANT keyword->plain | 24bd1998 2026-11-23 | 7a39b712 | open | 12 | `tests/lang/parser/error_statements.plum:14: plant x = 1` |
| BLOCK_COMMENT comment->plain | 6b300645 2026-11-24 | 6b300645 | 5ffec10c 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 8 | `tests/highlight/sample.plum:5: #[ A block comment spans lines,` |
| COMMENT comment->plain | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 7 | `tests/highlight/sample.plum:50: # Operators` |
| THROW keyword->plain | 78464442 2026-12-13 | 9042331b | 88e5aa95 2026-12-13 throw as an expression and ranges with a step (plumlang 2.4) | 7 | `tests/highlight/sample.plum:123: throw ValueError("bad value")` |
| IDENT plain->comment | 6b300645 2026-11-24 | 6b300645 | 5ffec10c 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 6 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| GOOD keyword->plain | 24bd1998 2026-11-23 | 7a39b712 | open | 5 | `tests/lang/lexer/keywords.plum:3: good bad true false none` |
| BRANCH keyword->plain | 24bd1998 2026-11-23 | 7a39b712 | open | 5 | `tests/lang/lexer/keywords.plum:2: plant root branch tree trait kind seed` |
| STRING_MID string->plain | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 5 | `tests/highlight/sample.plum:40: plant sized = "{name:<{width}}/{ratio:>{width}.{count + 2}` |
| INT number->string | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 5 | `tests/highlight/sample.plum:40: plant sized = "{name:<{width}}/{ratio:>{width}.{count + 2}` |
| LPAREN plain->string | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 5 | `tests/lang/strings/raw.plum:6: drop(doc)` |
| RPAREN plain->string | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 5 | `tests/lang/strings/raw.plum:6: drop(doc)` |
| STRING_TAIL string->plain | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 4 | `tests/lang/strings/error_format_width.plum:3: drop("[{"plum":<{width}}]")` |
| DOT plain->number | 88e5aa95 2026-12-13 | 88e5aa95 | c244377e 2026-12-13 Tuples: types, values, numbered items, patterns (plumlang 2. | 4 | `tests/lang/parser/tuples.plum:8: drop(pair.0, pair?.1, nested.0.1)` |
| ELSE keyword->plain | 24bd1998 2026-11-23 | 7a39b712 | open | 3 | `tests/lang/lexer/keywords.plum:4: if else match for in while break continue return` |
| BLOCK_COMMENT comment->string | 6b300645 2026-11-24 | 6b300645 | 5ffec10c 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 3 | `tests/highlight/sample.plum:5: #[ A block comment spans lines,` |
| BLOCK_COMMENT comment->keyword | 6b300645 2026-11-24 | 6b300645 | 5ffec10c 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 3 | `tests/highlight/sample.plum:5: #[ A block comment spans lines,` |
| RPAREN plain->comment | 6b300645 2026-11-24 | 6b300645 | 5ffec10c 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 3 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| INT number->comment | 6b300645 2026-11-24 | 6b300645 | 5ffec10c 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 3 | `tests/lang/fmt/block_comments.plum:20: plant d = #[ inside ]# 4` |
| BAD keyword->plain | 24bd1998 2026-11-23 | 7a39b712 | open | 2 | `tests/lang/lexer/keywords.plum:3: good bad true false none` |
| FOR keyword->plain | 24bd1998 2026-11-23 | 7a39b712 | open | 2 | `tests/lang/lexer/keywords.plum:4: if else match for in while break continue return` |
| WHILE keyword->plain | 24bd1998 2026-11-23 | 7a39b712 | open | 2 | `tests/lang/lexer/keywords.plum:4: if else match for in while break continue return` |
| CATCH keyword->plain | 24bd1998 2026-11-23 | 7a39b712 | open | 2 | `tests/lang/lexer/keywords.plum:5: and or not is as self super throw try catch finally spaw` |
| FINALLY keyword->plain | 24bd1998 2026-11-23 | 7a39b712 | open | 2 | `tests/lang/lexer/keywords.plum:5: and or not is as self super throw try catch finally spaw` |
| KIND keyword->plain | 24bd1998 2026-11-23 | 7a39b712 | open | 2 | `tests/lang/parser/error_keyword_field.plum:2: kind: int` |
| LPAREN plain->comment | 6b300645 2026-11-24 | 6b300645 | 5ffec10c 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 2 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| DOT plain->comment | 6b300645 2026-11-24 | 6b300645 | 5ffec10c 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 2 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| TREE keyword->plain | 6b300645 2026-11-24 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/lang/fmt/block_comments.plum:22: tree Pot {` |
| STAR plain->string | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/highlight/sample.plum:40: plant sized = "{name:<{width}}/{ratio:>{width}.{count + 2}` |
| STRING string->number | 78464442 2026-12-13 | c244377e | 7a39b712 2026-12-15 Parse Plumlang 2.5: chains, while plant, open slices, Channe | 2 | `tests/highlight/sample.plum:43: plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment"` |
| PLANT keyword->string | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/highlight/sample.plum:46: plant raw_block = r"""` |
| EQ plain->string | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/highlight/sample.plum:46: plant raw_block = r"""` |
| FLOAT number->plain | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/highlight/sample.plum:66: plant total = 0.0` |
| MATCH keyword->plain | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/highlight/sample.plum:115: plant label = match count {` |
| PLUS plain->string | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/lang/fmt/match_one_line.plum:13: plant e = "{x:<{x + 1}.{x}}"` |
| ROOT keyword->plain | 24bd1998 2026-11-23 | 7a39b712 | open | 1 | `tests/lang/lexer/keywords.plum:2: plant root branch tree trait kind seed` |
| BREAK keyword->plain | 24bd1998 2026-11-23 | 7a39b712 | open | 1 | `tests/lang/lexer/keywords.plum:4: if else match for in while break continue return` |
| WEAK keyword->plain | 24bd1998 2026-11-23 | 7a39b712 | open | 1 | `tests/lang/lexer/keywords.plum:5: and or not is as self super throw try catch finally spaw` |
| SEED keyword->plain | 6b300645 2026-11-24 | 6b300645 | 5ffec10c 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 1 | `tests/highlight/sample.plum:9: seed math` |
| COMMA plain->comment | 6b300645 2026-11-24 | 6b300645 | 5ffec10c 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 1 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| STRING string->comment | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:43: plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment"` |
| TRAIT keyword->plain | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:76: trait Named {` |
| DOC_COMMENT comment->plain | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:81: ## A doc comment: **Markdown**, shown on hover.` |
| COLON plain->string | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:84: value: int` |
| NONE keyword->plain | 78464442 2026-12-13 | 7a39b712 | open | 1 | `tests/highlight/sample.plum:85: parent: weak Node? = none` |
| RETURN keyword->plain | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:95: return match s {` |
| TRY keyword->plain | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:122: try {` |
| SPAWN keyword->plain | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:136: plant job = spawn ((n: int) => n * 2)(21)` |
| FLOAT number->string | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/lang/strings/error_format_type.plum:4: drop("{1.5:.{2.0}}")` |
| COMMA plain->string | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/lang/strings/raw.plum:7: drop(len(r"\n"), len("\n"))` |
| EQ_EQ plain->string | 78464442 2026-12-13 | 78464442 | 9042331b 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/lang/strings/raw.plum:8: drop(r"" == "")` |
