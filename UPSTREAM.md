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

3. **zed-plum** pins tree-sitter-plum `c244377` (before 2.5): `while plant` is unhighlighted, and a raw
   string containing `{2,3}` and `#` loses its colour. Fix: rev to `7a39b71`, check the queries for
   2.5 nodes, version 1.0.2.
4. **plum-mode (Emacs)**, before the MELPA PR:
   - code inside `{...}` interpolations is coloured as string (about 8,600 tokens on the corpus; only
     the braces get a face);
   - a string missing its closing quote runs on across lines until the next `"` (median 84 tokens
     damaged over 12 lines, up to 3,093), but the Plumlang lexer ends it at the end of the line.
5. **highlightjs-plum**: an unclosed string runs on across lines as in Emacs (median 39 tokens over 9
   lines); format specs (`{x:>8}`, `{x:<{w}}`) are left unstyled where every other highlighter colours
   them as part of the string. Fix in the repo, release to npm (no upstream PR needed).
6. **sublime-plum**, before Package Control (sublimehq/package_control_channel#9710): user type names
   (`Item`, `Result`) are scoped `storage.type`, which themes colour like keywords; the VS Code grammar
   uses `entity.name.type` / `support.type`. A scope-convention choice rather than a wrong class, but
   visible in every theme.

## Not bugs (inherent or policy)

- Tree-sitter, Zed and Helix leave keywords uncoloured in code that doesn't parse (error tests, a
  keyword list). Inherent to parser-based highlighting; measured in the paper, not fixed.
- The reference lexer treats `step` and `foreign` as identifiers and `plant` in `seed ./models/plant`
  as a keyword: the oracle's limits, handled by the style policy.
