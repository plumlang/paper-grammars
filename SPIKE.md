# Spike results (2027-01-01)

Reference lexer + 3 highlighters (VS Code TextMate, Tree-sitter, Pygments) on the whole corpus,
through one normaliser (`harness/run.py`, `make spike`). Pinned to plumlang `main` (after 2.6.0).

**Corpus:** 746 unique `.plum` files; 730 lex cleanly (54,561 lines, 1.34 M classified bytes);
16 are lexer-error tests and are skipped. Runtime: about 7 s.

| Highlighter | Raw agreement | With style policy | Disagreeing tokens (files) |
|---|---|---|---|
| TextMate (VS Code) | 98.53% | 100.00% | 1 (1) |
| Tree-sitter | 98.93% | 99.99% | 20 (6) |
| Pygments | 96.71% | 100.00% | 6 (4) |

## What the raw differences are

Almost all are **style choices**, not faults, and the style policy in `run.py` accepts either class:
`self`/`super` as variables, word operators (`and`, `or`, `not`, `in`, `is`, `as`) as operators,
built-in types (`int`, `list`, `map`, `Json`, ...) as keywords, module paths after `seed` as
strings, doc comments as Pygments `String.Doc`.

## What is left

1. **Parser-based highlighting degrades on invalid code.** Every remaining Tree-sitter difference is
   in a file that does not parse (error tests, a keyword list): keywords outside a grammatical
   context go unhighlighted. Regex highlighters don't have this problem. Editors show
   half-written code all the time, so this deserves its own RQ (truncate and mutate files to
   simulate typing).
2. **The oracle is imperfect too.** `step` and `foreign` are contextual keywords (identifiers to
   the lexer, keywords to the parser and to every highlighter); `plant` in `seed ./models/plant` is
   a keyword token inside a module path. The paper needs a lexer + parser oracle, or the policy
   has to state these cases.
3. **Normalisation mistakes look like bugs.** Two "faults" in the first run came from the
   normaliser itself (the `r` prefix of raw strings scoped `storage.type.string`, and the `}` that
   closes a nested `{width}` in a format). Each had to be checked by hand; the paper needs a
   validated mapping and a reported false-positive rate.
4. **A stale build gave false faults.** The installed Tree-sitter parser predated 2.5; pinning
   every highlighter to a commit is part of the method.

## What this means for the paper

On today's corpus the three maintained grammars agree with the lexer almost perfectly: the shared
sample and keyword checks from plumlang#117 work. Differential testing of *current* code alone is
not enough for a paper. The evidence has to come from:

- **History replay (RQ3):** run every past commit of every grammar over the corpus; count how many
  faults existed, how long they lived, and whether the harness would have caught them earlier
  than the keyword checks. The grammar repos have about 100 commits, over half of them fixes.
- **Editing states (new RQ):** prefixes and mutations of real files, where parser-based and
  regex-based highlighters should diverge most.
- **The other six highlighters** (Sublime, highlight.js, Emacs, Zed and Helix queries, the
  JetBrains copy), which have had less attention.
- **Generated programs** for rare constructs (nested formats, raw strings, block comments).

Next step: history replay for the TextMate grammar (branding, 28 commits) and Tree-sitter.
