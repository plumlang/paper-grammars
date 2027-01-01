# Bugs found by the harness that need fixing (2027-01-01)

Each was found by the paper's harness and checked by hand. "Our repo" means a plumlang-org repo
(we merge); "upstream" means someone else's repo, where the external-PR rules apply
(see ~/plumlang-org/EXTERNAL-PRS.md).

## Upstream (someone else's repo)

1. **Helix PR** (helix-editor/helix#16493, branch `forks/helix` `add-plum`). Pins tree-sitter-plum
   `4d17a58` (2026-11-23): raw strings, nested format widths (`"{x:<{w}}"`), tuples, `throw` as a value
   and all 2.5 syntax are wrong. Bumping the rev alone makes it worse: the Helix queries were written
   for the old grammar, so on current tree-sitter-plum doc comments (`##`) and block comments lose
   their colour. Fix: rev to `7a39b71`, and port the current `queries/*.scm` to Helix capture names.
   Measured on the corpus: 99.58% agreement pinned, 88.4% with a bare rev bump.
2. **Zed gallery PR** (zed-industries/extensions#8431, branch `forks/zed-extensions` `add-plum`).
   The submodule is zed-plum `90a1627`, whose grammar predates plumlang 2.4 and 2.5 (raw strings,
   nested format widths, tuples, `while plant`, `foreign`). Fix after item 3: move the submodule to the
   new zed-plum commit and bump the version in `extensions.toml`. Zed forbids agent-opened PRs and
   AI-written PR text: the user updates the branch and the PR text.

## Our repos (fix before the listings above, and before MELPA on 2027-01-13)

3. **zed-plum** — PR plumlang/zed-plum#8 (rev `7a39b71`, `foreign` keyword, 1.0.2). Pins tree-sitter-plum `c244377` (before 2.5): `while plant` is unhighlighted, and a raw
   string containing `{2,3}` and `#` loses its colour. Fix: rev to `7a39b71`, check the queries for
   2.5 nodes, version 1.0.2.
4. **plum-mode (Emacs)** — PR plumlang/plum-mode#4 (98.19% → 99.9975%). Before the MELPA PR:
   - code inside `{...}` interpolations is coloured as string (about 8,600 tokens on the corpus; only
     the braces get a face);
   - a string missing its closing quote runs on across lines until the next `"` (median 84 tokens
     damaged over 12 lines, up to 3,093), but the Plumlang lexer ends it at the end of the line.
5. **highlightjs-plum** — PR plumlang/highlightjs-plum#9 (unclosed string). An unclosed string runs on across lines as in Emacs (median 39 tokens over 9
   lines). The format specs turned out not to be a bug: the grammar scopes them `symbol`, the
   equivalent of TextMate's `constant.other.format-spec`, and the normaliser now treats both alike.
   Releasing to npm needs a version bump and tag after the merge.
6. **sublime-plum**: not a bug. Type references (`Item`, `Result`) are scoped `storage.type`, which is
   Sublime's convention (its Go syntax does the same); `entity.name.type` is for definitions, which
   Sublime indexes for Goto Symbol. The normaliser now maps `storage.type.plum` to plain, and Sublime
   agrees 100% with the lexer.

## Not bugs (inherent or policy)

- Tree-sitter, Zed and Helix leave keywords uncoloured in code that doesn't parse (error tests, a
  keyword list). Inherent to parser-based highlighting; measured in the paper, not fixed.
- The reference lexer treats `step` and `foreign` as identifiers and `plant` in `seed ./models/plant`
  as a keyword: the oracle's limits, handled by the style policy.
