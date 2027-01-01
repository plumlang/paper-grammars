# Paper 2: plan

Working title: **One Lexer, Nine Highlighters: Differential Testing of Syntax-Highlighting
Grammars Against a Reference Lexer**

Authors: Ayushman Bhattacharya, Anwesha Chakraborty (Elixpo). Preprint on arXiv (cs.SE, cross-list
cs.PL); later a venue (SLE is the natural fit).

## The problem

A language is highlighted by many grammars written in different formalisms (TextMate regex rules,
Sublime's stack-based syntax, Tree-sitter queries over a GLR parse, highlight.js modes, Pygments
regex lexers, Emacs font-lock). Each is a hand-written, partial re-implementation of the language's
lexical syntax. They drift from the compiler and from each other, and the usual tests (hand-written
snapshot files, keyword lists) only catch what their authors thought of.

Plumlang is an unusually clean setting to study this: one reference lexer (`plum tokens`), nine
highlighters maintained by the same people, a shared sample and keyword list (#117), and a full
history of every grammar.

## Highlighters under test

| # | Highlighter | Formalism | Runs headless via |
|---|---|---|---|
| 1 | VS Code (branding/vscode) | TextMate JSON | vscode-textmate + vscode-oniguruma (Node) |
| 2 | JetBrains (jetbrains-plum/textmate) | TextMate (copy) | same engine; checks copy drift |
| 3 | Sublime Text (sublime-plum) | sublime-syntax | syntect (Rust) |
| 4 | Tree-sitter (tree-sitter-plum) | GLR grammar + highlights.scm | tree-sitter CLI / py-tree-sitter |
| 5 | Zed (zed-plum) | Tree-sitter + its own highlights.scm | same parser, Zed's query |
| 6 | Helix (upstream PR) | Tree-sitter + its own query | same parser, Helix's query |
| 7 | highlight.js (highlightjs-plum) | JS modes | Node |
| 8 | Pygments (pygments-plum) | Python regex lexer | Python |
| 9 | Emacs (plum-mode) | font-lock regexes | emacs --batch |
| ref | `plum tokens` | the compiler's lexer | the binary |
| (+) | LSP semantic tokens | checker-aware | `plum lsp`; a second, semantic oracle |

## Research questions

- **RQ1 (prevalence).** How often, and on which constructs, do highlighters disagree with the
  reference lexer on real code?
- **RQ2 (taxonomy).** What kinds of disagreement occur (keyword drift, contextual keywords like
  `step`, string interpolation and nesting, raw and triple-quoted strings, nested block comments,
  numeric literals, operators), and which formalisms are prone to which?
- **RQ3 (effectiveness).** Does differential testing against the lexer find faults that the grammars'
  existing tests (snapshot files, keyword lists) miss? Compare with fault history mined from the
  grammar repositories.
- **RQ4 (generation).** How much of the corpus is needed, and do generated/mutated programs find
  more than real code?
- **RQ5 (cost of consistency).** Which parts of a grammar can be derived from the lexer's tables
  (keywords, operators, literal forms), and how many found faults would derivation have prevented?

## Method

1. **Normalisation.** Map every highlighter's output to a common, coarse class per character:
   keyword, identifier/name, number, string, string-escape, interpolation, comment, operator,
   punctuation, other. Publish the mapping tables; keep the classes coarse enough that style choices
   (e.g. "builtin" vs "function") are not counted as faults.
2. **Oracle.** The reference lexer gives the class of every character; the LSP's semantic tokens add
   a second view for identifiers (type, function, field).
3. **Corpus.** Real code: ~750 `.plum` files (~55k lines) from plumlang (tests, examples, stdlib),
   programs/ and the Orchard packages. Generated code: grammar-based generation from the parser,
   plus mutation of real files (insert interpolations, nest comments, change literal forms).
4. **Diff and minimise.** Character-level diff per file; reduce each disagreement to a minimal
   program with a delta-debugging reducer; deduplicate by (highlighter, construct).
5. **Triage.** Label each as a real fault, an intended approximation, or a normalisation artefact;
   two raters (both authors), report agreement.
6. **History.** Mine the git history of every grammar repo for fixes; ask which past faults the
   harness would have caught, and when.

## Threats to note early

Same maintainers wrote all grammars (less diversity than an ecosystem language: add one or two
external languages as a generalisation check, e.g. a language with a compiler lexer and several
community grammars); normalisation choices; Plumlang-specific syntax.

## Artifact

Private repo like paper 1 (harness, corpus pins, raw diffs, minimised cases, scripts that regenerate
every table), made public with the preprint.

## First steps

1. Feasibility spike: run the reference lexer + 3 highlighters (TextMate, Tree-sitter, Pygments) on
   the corpus through one normaliser; count disagreements.
2. If the spike finds real faults, add the other six and the generator.
3. Outline the paper (same structure as paper 1) once RQ1 numbers exist.
