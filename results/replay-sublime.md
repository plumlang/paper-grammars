# History replay: sublime

A: against today's corpus and lexer. B: against plumlang as it was on the last day the version was current (just before the next grammar version; today for the latest).

| version | date | subject | A agreement | A tokens | B agreement | B tokens | B files |
|---|---|---|---|---|---|---|---|
| 1f92ae4c | 2026-12-13 | Plumlang package for Sublime Text | 97.46% | 5189 | 96.91% | 1067 | 349 |
| 08110cbb | 2026-12-13 | Raw strings, one-line match arms and nested format | 97.68% | 4693 | 96.98% | 1027 | 358 |
| c767153d | 2026-12-13 | step after a range, and throw used as a value (plu | 97.68% | 4693 | 97.02% | 1091 | 391 |
| 022edf85 | 2026-12-13 | Tuples (plumlang 2.4) (#3) | 97.68% | 4689 | 97.31% | 2252 | 562 |

## Disagreement patterns in view B, with lifetimes

| pattern | first seen | last seen | fixed by | max tokens | example |
|---|---|---|---|---|---|
| IDENT plain->keyword | 1f92ae4c 2026-12-13 | 022edf85 | open | 2252 | `bench/cart.plum:9: tree Book : Item {` |
| FORMAT_HEAD string->plain | 1f92ae4c 2026-12-13 | 1f92ae4c | 08110cbb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 18 | `tests/highlight/sample.plum:40: plant sized = "{name:<{width}}/{ratio:>{width}.{count + 2}` |
| STRING string->plain | 1f92ae4c 2026-12-13 | 1f92ae4c | 08110cbb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 18 | `tests/highlight/sample.plum:43: plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment"` |
| STRING string->error | 1f92ae4c 2026-12-13 | 1f92ae4c | 08110cbb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 6 | `tests/highlight/sample.plum:43: plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment"` |
| FORMAT string->plain | 1f92ae4c 2026-12-13 | 1f92ae4c | 08110cbb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 5 | `tests/highlight/sample.plum:40: plant sized = "{name:<{width}}/{ratio:>{width}.{count + 2}` |
| DOT plain->number | c767153d 2026-12-13 | c767153d | 022edf85 2026-12-13 Tuples (plumlang 2.4) (#3) | 4 | `tests/lang/parser/tuples.plum:8: drop(pair.0, pair?.1, nested.0.1)` |
| STRING string->number | 1f92ae4c 2026-12-13 | 1f92ae4c | 08110cbb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/highlight/sample.plum:43: plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment"` |
| FORMAT_HEAD string->number | 1f92ae4c 2026-12-13 | 1f92ae4c | 08110cbb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/lang/strings/error_format_nested.plum:5: drop("{1:5.2{w}}")` |
| FORMAT string->number | 1f92ae4c 2026-12-13 | 1f92ae4c | 08110cbb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/lang/strings/error_format_nested.plum:4: drop("{1:{fill}<5}")` |
| RPAREN plain->string | 1f92ae4c 2026-12-13 | 1f92ae4c | 08110cbb 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/lang/strings/raw.plum:2: drop(r"C:\Users\plum\")` |
