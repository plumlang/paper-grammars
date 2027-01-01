# History replay: pygments

A: against today's corpus and lexer. B: against plumlang as it was on the last day the version was current (just before the next grammar version; today for the latest).

| version | date | subject | A agreement | A tokens | B agreement | B tokens | B files |
|---|---|---|---|---|---|---|---|
| e5579e1c | 2026-11-24 | Plumlang lexer plugin for Pygments | 99.73% | 764 | 99.99% | 5 | 269 |
| 71ed5413 | 2026-11-24 | Version 1.0.0 (#1) | 99.73% | 764 | 99.85% | 37 | 290 |
| 7a1c8923 | 2026-11-24 | Block comments #[ ... ]# and doc comments ## (plum | 99.74% | 733 | 99.70% | 197 | 349 |
| e22c5f10 | 2026-12-13 | Raw strings, one-line match arms and nested format | 100.00% | 10 | 99.99% | 6 | 358 |
| 8a91063f | 2026-12-13 | step after a range, and throw used as a value (plu | 100.00% | 10 | 99.99% | 10 | 391 |
| bc55fc67 | 2026-12-13 | Tuples (plumlang 2.4) (#6) | 100.00% | 6 | 100.00% | 6 | 562 |

## Disagreement patterns in view B, with lifetimes

| pattern | first seen | last seen | fixed by | max tokens | example |
|---|---|---|---|---|---|
| IDENT plain->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 63 | `tests/highlight/sample.plum:89: tree Leaf : Node {` |
| COMMA plain->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 25 | `tests/highlight/sample.plum:132: drop(node is Named, int("42"), float(3), str(good), count` |
| STRING string->plain | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 18 | `tests/highlight/sample.plum:43: plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment"` |
| RPAREN plain->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 17 | `tests/highlight/sample.plum:94: branch area(s: Shape) -> float {` |
| LPAREN plain->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 16 | `tests/highlight/sample.plum:94: branch area(s: Shape) -> float {` |
| BLOCK_COMMENT comment->plain | 71ed5413 2026-11-24 | 71ed5413 | 7a1c8923 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 8 | `tests/highlight/sample.plum:5: #[ A block comment spans lines,` |
| INT number->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 7 | `tests/highlight/sample.plum:103: for i in 0..3 {` |
| IDENT plain->comment | 71ed5413 2026-11-24 | 71ed5413 | 7a1c8923 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 6 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| COMMENT comment->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 5 | `tests/highlight/sample.plum:93: ### Three hashes: an ordinary comment.` |
| PLANT keyword->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 5 | `tests/highlight/sample.plum:115: plant label = match count {` |
| EQ plain->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 5 | `tests/highlight/sample.plum:115: plant label = match count {` |
| COLON plain->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 4 | `tests/highlight/sample.plum:89: tree Leaf : Node {` |
| DOT plain->number | 8a91063f 2026-12-13 | 8a91063f | bc55fc67 2026-12-13 Tuples (plumlang 2.4) (#6) | 4 | `tests/lang/parser/tuples.plum:8: drop(pair.0, pair?.1, nested.0.1)` |
| PLANT keyword->plain | e5579e1c 2026-11-24 | bc55fc67 | open | 3 | `examples/garden/main.plum:3: seed ./models/plant as plants` |
| BLOCK_COMMENT comment->keyword | 71ed5413 2026-11-24 | 71ed5413 | 7a1c8923 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 3 | `tests/highlight/sample.plum:5: #[ A block comment spans lines,` |
| BLOCK_COMMENT comment->string | 71ed5413 2026-11-24 | 71ed5413 | 7a1c8923 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 3 | `tests/highlight/sample.plum:5: #[ A block comment spans lines,` |
| RPAREN plain->comment | 71ed5413 2026-11-24 | 71ed5413 | 7a1c8923 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 3 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| INT number->comment | 71ed5413 2026-11-24 | 71ed5413 | 7a1c8923 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 3 | `tests/lang/fmt/block_comments.plum:20: plant d = #[ inside ]# 4` |
| DOT plain->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 3 | `tests/highlight/sample.plum:133: plant parent_name = node.parent?.name() ?? "orphan"` |
| LPAREN plain->comment | 71ed5413 2026-11-24 | 71ed5413 | 7a1c8923 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 2 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| DOT plain->comment | 71ed5413 2026-11-24 | 71ed5413 | 7a1c8923 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 2 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| STRING string->number | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/highlight/sample.plum:43: plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment"` |
| MATCH keyword->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/highlight/sample.plum:115: plant label = match count {` |
| ROOT keyword->plain | e5579e1c 2026-11-24 | bc55fc67 | open | 1 | `tests/lang/lexer/keywords.plum:2: plant root branch tree trait kind seed` |
| TREE keyword->plain | e5579e1c 2026-11-24 | bc55fc67 | open | 1 | `tests/lang/lexer/keywords.plum:2: plant root branch tree trait kind seed` |
| KIND keyword->plain | e5579e1c 2026-11-24 | bc55fc67 | open | 1 | `tests/lang/lexer/keywords.plum:2: plant root branch tree trait kind seed` |
| COMMA plain->comment | 71ed5413 2026-11-24 | 71ed5413 | 7a1c8923 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 1 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| TREE keyword->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:89: tree Leaf : Node {` |
| BRANCH keyword->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:94: branch area(s: Shape) -> float {` |
| ARROW plain->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:94: branch area(s: Shape) -> float {` |
| FOR keyword->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:103: for i in 0..3 {` |
| IN keyword->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:103: for i in 0..3 {` |
| DOT_DOT plain->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:103: for i in 0..3 {` |
| WHILE keyword->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:112: while count > 100 {` |
| GREATER plain->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:112: while count > 100 {` |
| TRY keyword->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:122: try {` |
| CATCH keyword->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:124: } catch e: ValueError {` |
| FINALLY keyword->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:126: } finally {` |
| IS keyword->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:132: drop(node is Named, int("42"), float(3), str(good), count` |
| GOOD keyword->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:132: drop(node is Named, int("42"), float(3), str(good), count` |
| AS keyword->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:132: drop(node is Named, int("42"), float(3), str(good), count` |
| QUESTION_DOT plain->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:133: plant parent_name = node.parent?.name() ?? "orphan"` |
| QUESTION_QUESTION plain->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:133: plant parent_name = node.parent?.name() ?? "orphan"` |
| SPAWN keyword->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:136: plant job = spawn ((n: int) => n * 2)(21)` |
| FAT_ARROW plain->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:136: plant job = spawn ((n: int) => n * 2)(21)` |
| STAR plain->string | 7a1c8923 2026-11-24 | 7a1c8923 | e22c5f10 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:136: plant job = spawn ((n: int) => n * 2)(21)` |
