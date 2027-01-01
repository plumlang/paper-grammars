# History replay: hljs

A: against today's corpus and lexer. B: against plumlang as it was on the last day the version was current (just before the next grammar version; today for the latest).

| version | date | subject | A agreement | A tokens | B agreement | B tokens | B files |
|---|---|---|---|---|---|---|---|
| 6785c406 | 2026-11-24 | Plumlang grammar for highlight.js | 99.67% | 744 | 99.81% | 48 | 290 |
| 967261ef | 2026-11-24 | Block comments #[ ... ]# and doc comments ## (plum | 99.70% | 696 | 99.87% | 87 | 349 |
| 6177bdeb | 2026-12-13 | Raw strings, one-line match arms and nested format | 100.00% | 4 | 100.00% | 0 | 358 |
| 8206c863 | 2026-12-13 | step after a range, and throw used as a value (plu | 100.00% | 4 | 100.00% | 4 | 391 |
| f36916c7 | 2026-12-13 | Tuples (plumlang 2.4) (#7) | 100.00% | 0 | 100.00% | 0 | 562 |
| eab05a38 | 2027-01-01 | An unclosed string ends with its line, as in the l | 100.00% | 0 | 100.00% | 0 | 562 |

## Disagreement patterns in view B, with lifetimes

| pattern | first seen | last seen | fixed by | max tokens | example |
|---|---|---|---|---|---|
| IDENT plain->string | 6785c406 2026-11-24 | 967261ef | 6177bdeb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 32 | `tests/lang/lexer/block_comments.plum:9: plant a = #[ in the middle ]# 1` |
| STRING string->plain | 967261ef 2026-11-24 | 967261ef | 6177bdeb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 14 | `tests/highlight/sample.plum:43: plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment"` |
| RPAREN plain->string | 967261ef 2026-11-24 | 967261ef | 6177bdeb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 10 | `tests/lang/strings/raw.plum:2: drop(r"C:\Users\plum\")` |
| LPAREN plain->string | 967261ef 2026-11-24 | 967261ef | 6177bdeb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 9 | `tests/lang/strings/raw.plum:3: drop(r"\d+\.\d*{2,3}")` |
| BLOCK_COMMENT comment->string | 6785c406 2026-11-24 | 6785c406 | 967261ef 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 6 | `tests/highlight/sample.plum:5: #[ A block comment spans lines,` |
| BLOCK_COMMENT comment->plain | 6785c406 2026-11-24 | 6785c406 | 967261ef 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 6 | `tests/highlight/sample.plum:5: #[ A block comment spans lines,` |
| IDENT plain->comment | 6785c406 2026-11-24 | 6785c406 | 967261ef 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 6 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| INT number->string | 6785c406 2026-11-24 | 967261ef | 6177bdeb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 5 | `tests/lang/lexer/block_comments.plum:9: plant a = #[ in the middle ]# 1` |
| PLANT keyword->string | 6785c406 2026-11-24 | 967261ef | 6177bdeb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 4 | `tests/lang/lexer/block_comments.plum:9: plant a = #[ in the middle ]# 1` |
| EQ plain->string | 6785c406 2026-11-24 | 967261ef | 6177bdeb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 4 | `tests/lang/lexer/block_comments.plum:9: plant a = #[ in the middle ]# 1` |
| PLUS plain->string | 6785c406 2026-11-24 | 967261ef | 6177bdeb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 4 | `tests/lang/lexer/block_comments.plum:12: plant c = 3 + #[` |
| DOT plain->number | 8206c863 2026-12-13 | 8206c863 | f36916c7 2026-12-13 Tuples (plumlang 2.4) (#7) | 4 | `tests/lang/parser/tuples.plum:8: drop(pair.0, pair?.1, nested.0.1)` |
| BLOCK_COMMENT comment->keyword | 6785c406 2026-11-24 | 6785c406 | 967261ef 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 3 | `tests/highlight/sample.plum:5: #[ A block comment spans lines,` |
| RPAREN plain->comment | 6785c406 2026-11-24 | 6785c406 | 967261ef 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 3 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| LPAREN plain->comment | 6785c406 2026-11-24 | 6785c406 | 967261ef 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 2 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| DOT plain->comment | 6785c406 2026-11-24 | 6785c406 | 967261ef 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 2 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| STAR plain->string | 967261ef 2026-11-24 | 967261ef | 6177bdeb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/highlight/sample.plum:40: plant sized = "{name:<{width}}/{ratio:>{width}.{count + 2}` |
| STRING string->number | 967261ef 2026-11-24 | 967261ef | 6177bdeb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/highlight/sample.plum:43: plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment"` |
| COMMA plain->comment | 6785c406 2026-11-24 | 6785c406 | 967261ef 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 1 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| INT number->comment | 6785c406 2026-11-24 | 6785c406 | 967261ef 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 1 | `tests/lang/fmt/block_comments.plum:20: plant d = #[ inside ]# 4` |
| STRING string->comment | 6785c406 2026-11-24 | 6785c406 | 967261ef 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 1 | `tests/lang/lexer/block_comments.plum:14: plant s = "#[ not a comment ]#"` |
| FLOAT number->string | 967261ef 2026-11-24 | 967261ef | 6177bdeb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/lang/strings/error_format_type.plum:4: drop("{1.5:.{2.0}}")` |
| COMMA plain->string | 967261ef 2026-11-24 | 967261ef | 6177bdeb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/lang/strings/raw.plum:7: drop(len(r"\n"), len("\n"))` |
| EQ_EQ plain->string | 967261ef 2026-11-24 | 967261ef | 6177bdeb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/lang/strings/raw.plum:8: drop(r"" == "")` |
