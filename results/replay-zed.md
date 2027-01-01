# History replay: zed

A: against today's corpus and lexer. B: against plumlang as it was on the last day the version was current (just before the next grammar version; today for the latest).

| version | date | subject | A agreement | A tokens | B agreement | B tokens | B files |
|---|---|---|---|---|---|---|---|
| f0b17f50 | 2026-11-24 | Extension manifest, licence and notice | load error | | | | |
| d0d61c50 | 2026-11-24 | Language config and Tree-sitter queries | 99.59% | 746 | 99.95% | 15 | 269 |
| d073fd84 | 2026-11-24 | Version 1.0.0 (#1) | 99.59% | 746 | 99.81% | 49 | 290 |
| 90a16273 | 2026-11-24 | Block comments #[ ... ]# and doc comments ## (plum | 99.61% | 712 | 99.62% | 191 | 349 |
| 0129a203 | 2026-12-13 | Raw strings, one-line match arms and nested format | 99.97% | 80 | 99.95% | 22 | 358 |
| a38ae5b9 | 2026-12-13 | Grammar: tree-sitter-plum with throw expressions a | 99.98% | 69 | 99.96% | 24 | 391 |
| ae330dc5 | 2026-12-13 | Grammar: tree-sitter-plum with tuples; tuple items | 99.99% | 31 | 99.97% | 31 | 562 |
| 8dad1971 | 2027-01-01 | Grammar: tree-sitter-plum with Plumlang 2.5 (while | 99.99% | 20 | 99.98% | 20 | 562 |

## Disagreement patterns in view B, with lifetimes

| pattern | first seen | last seen | fixed by | max tokens | example |
|---|---|---|---|---|---|
| INT number->plain | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 48 | `tests/highlight/sample.plum:51: plant math_ops = 1 + 2 - 3 * 4 / 5 // 6 % 7 ** 2` |
| IDENT plain->string | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 27 | `tests/highlight/sample.plum:40: plant sized = "{name:<{width}}/{ratio:>{width}.{count + 2}` |
| STRING string->plain | 90a16273 2026-11-24 | ae330dc5 | 8dad1971 2027-01-01 Grammar: tree-sitter-plum with Plumlang 2.5 (while plant, fo | 21 | `tests/highlight/sample.plum:43: plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment"` |
| PLANT keyword->plain | d0d61c50 2026-11-24 | 8dad1971 | open | 12 | `tests/lang/parser/error_statements.plum:14: plant x = 1` |
| BLOCK_COMMENT comment->plain | d073fd84 2026-11-24 | d073fd84 | 90a16273 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 8 | `tests/highlight/sample.plum:5: #[ A block comment spans lines,` |
| COMMENT comment->plain | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 7 | `tests/highlight/sample.plum:50: # Operators` |
| THROW keyword->plain | 90a16273 2026-11-24 | 0129a203 | a38ae5b9 2026-12-13 Grammar: tree-sitter-plum with throw expressions and range s | 7 | `tests/highlight/sample.plum:123: throw ValueError("bad value")` |
| IDENT plain->comment | d073fd84 2026-11-24 | d073fd84 | 90a16273 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 6 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| GOOD keyword->plain | d0d61c50 2026-11-24 | 8dad1971 | open | 5 | `tests/lang/lexer/keywords.plum:3: good bad true false none` |
| BRANCH keyword->plain | d0d61c50 2026-11-24 | 8dad1971 | open | 5 | `tests/lang/lexer/keywords.plum:2: plant root branch tree trait kind seed` |
| STRING_MID string->plain | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 5 | `tests/highlight/sample.plum:40: plant sized = "{name:<{width}}/{ratio:>{width}.{count + 2}` |
| INT number->string | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 5 | `tests/highlight/sample.plum:40: plant sized = "{name:<{width}}/{ratio:>{width}.{count + 2}` |
| LPAREN plain->string | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 5 | `tests/lang/strings/raw.plum:6: drop(doc)` |
| RPAREN plain->string | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 5 | `tests/lang/strings/raw.plum:6: drop(doc)` |
| STRING_TAIL string->plain | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 4 | `tests/lang/strings/error_format_width.plum:3: drop("[{"plum":<{width}}]")` |
| DOT plain->number | a38ae5b9 2026-12-13 | a38ae5b9 | ae330dc5 2026-12-13 Grammar: tree-sitter-plum with tuples; tuple items and root  | 4 | `tests/lang/parser/tuples.plum:8: drop(pair.0, pair?.1, nested.0.1)` |
| ELSE keyword->plain | d0d61c50 2026-11-24 | 8dad1971 | open | 3 | `tests/lang/lexer/keywords.plum:4: if else match for in while break continue return` |
| BLOCK_COMMENT comment->string | d073fd84 2026-11-24 | d073fd84 | 90a16273 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 3 | `tests/highlight/sample.plum:5: #[ A block comment spans lines,` |
| BLOCK_COMMENT comment->keyword | d073fd84 2026-11-24 | d073fd84 | 90a16273 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 3 | `tests/highlight/sample.plum:5: #[ A block comment spans lines,` |
| RPAREN plain->comment | d073fd84 2026-11-24 | d073fd84 | 90a16273 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 3 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| INT number->comment | d073fd84 2026-11-24 | d073fd84 | 90a16273 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 3 | `tests/lang/fmt/block_comments.plum:20: plant d = #[ inside ]# 4` |
| BAD keyword->plain | d0d61c50 2026-11-24 | 8dad1971 | open | 2 | `tests/lang/lexer/keywords.plum:3: good bad true false none` |
| FOR keyword->plain | d0d61c50 2026-11-24 | 8dad1971 | open | 2 | `tests/lang/lexer/keywords.plum:4: if else match for in while break continue return` |
| WHILE keyword->plain | d0d61c50 2026-11-24 | 8dad1971 | open | 2 | `tests/lang/lexer/keywords.plum:4: if else match for in while break continue return` |
| CATCH keyword->plain | d0d61c50 2026-11-24 | 8dad1971 | open | 2 | `tests/lang/lexer/keywords.plum:5: and or not is as self super throw try catch finally spaw` |
| FINALLY keyword->plain | d0d61c50 2026-11-24 | 8dad1971 | open | 2 | `tests/lang/lexer/keywords.plum:5: and or not is as self super throw try catch finally spaw` |
| KIND keyword->plain | d0d61c50 2026-11-24 | 8dad1971 | open | 2 | `tests/lang/parser/error_keyword_field.plum:2: kind: int` |
| LPAREN plain->comment | d073fd84 2026-11-24 | d073fd84 | 90a16273 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 2 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| DOT plain->comment | d073fd84 2026-11-24 | d073fd84 | 90a16273 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 2 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| TREE keyword->plain | d073fd84 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/lang/fmt/block_comments.plum:22: tree Pot {` |
| STAR plain->string | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/highlight/sample.plum:40: plant sized = "{name:<{width}}/{ratio:>{width}.{count + 2}` |
| STRING string->number | 90a16273 2026-11-24 | ae330dc5 | 8dad1971 2027-01-01 Grammar: tree-sitter-plum with Plumlang 2.5 (while plant, fo | 2 | `tests/highlight/sample.plum:43: plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment"` |
| PLANT keyword->string | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/highlight/sample.plum:46: plant raw_block = r"""` |
| EQ plain->string | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/highlight/sample.plum:46: plant raw_block = r"""` |
| FLOAT number->plain | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/highlight/sample.plum:66: plant total = 0.0` |
| MATCH keyword->plain | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/highlight/sample.plum:115: plant label = match count {` |
| PLUS plain->string | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 2 | `tests/lang/fmt/match_one_line.plum:13: plant e = "{x:<{x + 1}.{x}}"` |
| ROOT keyword->plain | d0d61c50 2026-11-24 | 8dad1971 | open | 1 | `tests/lang/lexer/keywords.plum:2: plant root branch tree trait kind seed` |
| BREAK keyword->plain | d0d61c50 2026-11-24 | 8dad1971 | open | 1 | `tests/lang/lexer/keywords.plum:4: if else match for in while break continue return` |
| WEAK keyword->plain | d0d61c50 2026-11-24 | 8dad1971 | open | 1 | `tests/lang/lexer/keywords.plum:5: and or not is as self super throw try catch finally spaw` |
| SEED keyword->plain | d073fd84 2026-11-24 | d073fd84 | 90a16273 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 1 | `tests/highlight/sample.plum:9: seed math` |
| COMMA plain->comment | d073fd84 2026-11-24 | d073fd84 | 90a16273 2026-11-24 Block comments #[ ... ]# and doc comments ## (plumlang#161)  | 1 | `tests/lang/basics/block_comments.plum:41: drop(Bed(2).plants(), #[ an argument ]# water(We` |
| STRING string->comment | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:43: plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment"` |
| TRAIT keyword->plain | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:76: trait Named {` |
| DOC_COMMENT comment->plain | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:81: ## A doc comment: **Markdown**, shown on hover.` |
| COLON plain->string | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:84: value: int` |
| NONE keyword->plain | 90a16273 2026-11-24 | 8dad1971 | open | 1 | `tests/highlight/sample.plum:85: parent: weak Node? = none` |
| RETURN keyword->plain | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:95: return match s {` |
| TRY keyword->plain | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:122: try {` |
| SPAWN keyword->plain | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/highlight/sample.plum:136: plant job = spawn ((n: int) => n * 2)(21)` |
| FLOAT number->string | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/lang/strings/error_format_type.plum:4: drop("{1.5:.{2.0}}")` |
| COMMA plain->string | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/lang/strings/raw.plum:7: drop(len(r"\n"), len("\n"))` |
| EQ_EQ plain->string | 90a16273 2026-11-24 | 90a16273 | 0129a203 2026-12-13 Raw strings, one-line match arms and nested format widths (p | 1 | `tests/lang/strings/raw.plum:8: drop(r"" == "")` |
