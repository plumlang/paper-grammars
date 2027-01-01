# Faults found by the harness

The faults in released or submitted Plumlang highlighters that the harness found, each checked by
hand, with where it was fixed. This is Table VI of the paper. Status as of 1 January 2027.

## Fixed

| Highlighter | Fault | Fixed in |
|---|---|---|
| Emacs (plum-mode) | Code inside `{...}` interpolations coloured as string (about 8,600 tokens on the corpus) | [plum-mode#4](https://github.com/plumlang/plum-mode/pull/4) |
| Emacs (plum-mode) | A string missing its closing quote runs on across lines (median 84 tokens damaged, up to 3,093); the lexer ends it at the end of the line | [plum-mode#4](https://github.com/plumlang/plum-mode/pull/4) |
| Emacs (plum-mode) | Code in a string nested inside an interpolation, `"a {"b {x}"} c"`, coloured as string | [plum-mode#5](https://github.com/plumlang/plum-mode/pull/5) |
| Emacs (plum-mode) | A backslash left outside a string hides the next quote from Emacs' parser, and the rest of the file swaps string and code (up to 1,595 tokens) | [plum-mode#5](https://github.com/plumlang/plum-mode/pull/5) |
| highlight.js | A string missing its closing quote runs on across lines (median 39 tokens damaged) | [highlightjs-plum#9](https://github.com/plumlang/highlightjs-plum/pull/9) |
| Zed extension | Pins a Tree-sitter grammar from before Plumlang 2.5: `while plant`, `foreign`, and raw strings containing `{2,3}` | [zed-plum#8](https://github.com/plumlang/zed-plum/pull/8) |
| JetBrains plugin | Ships a copy of the TextMate grammar from 24 November 2026, before the 13 December fixes | [jetbrains-plum#1](https://github.com/plumlang/jetbrains-plum/pull/1) |

## In pull requests

| Editor | Fault | Pull request |
|---|---|---|
| Zed extension registry | Lists a zed-plum revision from before the fix above | [zed-industries/extensions#8431](https://github.com/zed-industries/extensions/pull/8431) |
| Helix | The submission pins the grammar of 23 November 2026. Bumping the pin alone is worse (88.4% agreement instead of 99.6%), because the Helix queries were written for the old grammar's node types; with the queries ported, agreement is 99.99% | [helix-editor/helix#16493](https://github.com/helix-editor/helix/pull/16493) |

## Checked and not faults

- **Sublime Text** scopes type references such as `Item` as `storage.type`, Sublime's convention
  for types in use; the normaliser maps it to plain.
- **highlight.js** scopes format specs as `symbol`, its equivalent of TextMate's
  `constant.other.format-spec`.
- **Tree-sitter, Zed and Helix** leave keywords uncoloured in code that does not parse (error tests,
  the lexer's keyword list). This is inherent to parser-based highlighting; the paper measures it.
- **The reference lexer** treats `step` and `foreign` as identifiers, and `plant` in
  `seed ./models/plant` as a keyword. These are the oracle's limits, handled by the style policy.
