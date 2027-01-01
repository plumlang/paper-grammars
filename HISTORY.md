# History replay (2027-01-01)

`harness/replay.py textmate` runs all 12 versions of the VS Code TextMate grammar (branding, Aug to
Dec 2026) over two corpora. Full tables: `results/replay-textmate.md`.

- **View A**: every version against today's corpus and lexer (730 files).
- **View B**: every version against plumlang as it was on the *last day the version was current*
  (that commit's `.plum` files and its lexer, built per commit). That is the code users were
  actually writing while the version shipped, so a B disagreement is a fault of that version or
  a lag behind the language. Versions before the plumlang repository (2026-11-12) belong to an
  earlier prototype of the language and get view A only.

| version | date | A agreement | B agreement | B tokens (files) |
|---|---|---|---|---|
| a63693e | 08-30 | 71.76% | — | — |
| c148745 | 09-03 | 70.03% | — | — |
| 78f9ce4 | 09-03 | 70.03% | — | — |
| e6995dd | 09-04 | 75.37% | — | — |
| 0eb5251 | 09-10 | 77.84% | — | — |
| 13c39b5 | 10-11 | 96.24% | — | — |
| ee17223 | 11-15 | 96.24% | 93.84% | 2,767 (283) |
| c92f5cd | 11-24 | 99.77% | 99.86% | 31 (290) |
| 044bbe6 | 11-24 | 99.78% | 99.95% | 53 (349) |
| 8afb8e8 | 12-13 | 100.00% | 100.00% | 0 (358) |
| 58402b2 | 12-13 | 100.00% | 100.00% | 4 (391) |
| 0a08855 | 12-13 | 100.00% | 100.00% | 1 (562) |

## Faults the replay recovers (view B), with lifetimes

- **No interpolation support** (ee17223, 9 days): code inside `{...}` in strings coloured as string
  (identifiers 663 tokens, `.`, `(`, `?? `, operators). Fixed by c92f5cd, the rewrite with tests.
- **Missing keywords** (ee17223): `good`/`bad` (517), `tree`, `seed`, `try`/`catch`/`throw`,
  `trait`, `spawn`, `match`, `kind`, `weak`, `finally`. Fixed by c92f5cd.
- **Block comments `#[ ]#` missing** (c92f5cd, same day): fixed by 044bbe6 (plumlang#161).
- **Parenthesised expressions in interpolation** (`{(x ?? "").upper()}`): `)` coloured as string,
  ee17223 to 044bbe6, **19 days**, fixed by 8afb8e8.
- **Raw strings** shown as an error and **nested format widths** (`{x:<{w}}`) losing colour:
  044bbe6, fixed by 8afb8e8.
- Today: one token, a literal in an invalid destructuring pattern in an error test.

This matches what the project knew (the TextMate grammar "already wrong", plumlang#117 and
branding#8), and the replay dates each fault and names its fix.

## Method notes

- Pattern keys `(token kind, ref class, got class)` merge distinct faults: `INT number->plain`
  shows as open since 11-15, but the 11-15 case was fixed and today's single token is a different
  construct. Next: key faults by a minimised construct, not by class pair.
- The lexer-only oracle needed a fallback for lexers before `plum_lex_comments` (comments taken
  from the gaps between tokens, `-DNO_COMMENTS`).
- Runtime: 26 s for 12 versions, both views.

## Tree-sitter (`harness/replay.py treesitter`)

Nine versions (every commit that changed `src/parser.c`, `src/scanner.c` or
`queries/highlights.scm`), each parser compiled from its committed `parser.c` and loaded through
ctypes. 21 s. Full tables: `results/replay-treesitter.md`.

| version | date | A agreement | B agreement | B tokens (files) |
|---|---|---|---|---|
| 24bd199 | 11-23 | 99.61% | 99.95% | 15 (264) |
| 88533d3 | 11-23 | 99.59% | 99.95% | 15 (269) |
| 6b30064 | 11-24 | 99.59% | 99.81% | 49 (290) |
| 5ffec10 | 11-24 | 99.61% | 99.97% | 15 (323) |
| 7846444 | 12-13 | 99.61% | 99.62% | 191 (349) |
| 9042331 | 12-13 | 99.97% | 99.95% | 22 (358) |
| 88e5aa9 | 12-13 | 99.98% | 99.96% | 24 (391) |
| c244377 | 12-13 | 99.99% | 99.97% | 31 (561) |
| 7a39b71 | 12-15 | 99.99% | 99.98% | 20 (562) |

Faults recovered:

- **Block comments `#[ ]#`** (1.0.0, 6b30064): parsed as code, so comment text became keywords,
  strings and names. Fixed the same day (5ffec10, plumlang#161), as in TextMate.
- **Language lag with an error cascade** (7846444): plumlang 2.4 added raw strings and nested
  format widths hours before the grammar. One unparseable raw string broke the highlighting of
  the code *after* it: numbers, comments, `match`, `tree`, `=` and `plant` lost their colour
  (191 tokens, against 0 for TextMate at the same time). Regex highlighters fail locally; a
  parser-based highlighter fails from the error onwards. This is worth quantifying (tokens
  affected per unknown construct).
- **Raw string containing `{2,3}` and `#`** (`r"^\d+(\.\d*)?{2,3} # not a comment"`): part of it lost
  its string colour from 7846444 until 7a39b71 (12-13 to 12-15, **2 days**).
- **Tuple index `pair.0`**: the `.` coloured as part of a number (88e5aa9), fixed by the tuples
  commit (c244377).
- **`throw` as an expression**: not a keyword until 88e5aa9.
- **Open today**: only in files that do not parse (error tests, the keyword list): keywords outside
  a grammatical context go uncoloured. Same finding as the spike.

## TextMate and Tree-sitter compared

- Both had the same block-comment gap on 11-24 and both fixed it the same day: the shared sample
  (plumlang#117, added that day) drove both fixes.
- TextMate's worst period (ee17223: no interpolation, missing keywords) predates the shared sample;
  Tree-sitter was written after the syntax settled and never had those faults.
- Language changes reach both grammars within hours (same maintainers, coordinated releases).
  That keeps B agreement high, and it is untypical of languages whose grammars are maintained by
  different communities: the external-language study matters for generalising.
- Failure shape differs: TextMate fails at the construct, Tree-sitter from the construct onward.

## Next

1. Key faults by construct (minimise each disagreement to a small program; dedupe).
2. Measure the error cascade: for each unknown construct, how many following tokens lose their class.
3. Replay Pygments, highlight.js, Sublime, Zed and Emacs.
3. Compare with the repos' own tests: at each version, did the grammar's test suite pass while
   the harness showed faults? That is RQ3.
