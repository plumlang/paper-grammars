# One Lexer, Nine Highlighters

**Differential Testing of Syntax-Highlighting Grammars Against a Reference Lexer**

Ayushman Bhattacharya and Anwesha Chakraborty (Elixpo). Preprint in preparation.

## What this is about

When you open code in an editor, keywords, strings, numbers and comments are shown in different
colours. This is *syntax highlighting*. It's the first language tool most programmers meet, and
the one they look at most.

For a programming language to look right everywhere, someone has to write a separate highlighter
for every editor and website: one for VS Code, one for Sublime Text, one for Emacs, one for Zed and
Helix, one for documentation sites, and so on. Each is written by hand, in its own format, and each
one repeats the same rules about what the language looks like. Over time they drift apart, from the
language and from each other. Their tests rarely notice, because a test only checks the examples
someone thought to write down.

The language's own compiler already knows the right answer: it knows exactly where every keyword,
string and comment begins and ends. We use it as the judge. We run the compiler and every
highlighter over the same code, compare their answers for every character, and shrink each
disagreement down to a program a few lines long that shows the problem.

We did this for [Plumlang](https://github.com/plumlang/plumlang), a programming language with
nine highlighters maintained alongside it.

## What we found

- **Today's highlighters are almost perfect on finished code.** On 730 real files (about 55,000
  lines), they agree with the compiler on practically every character.
- **Their history tells a different story.** We replayed all 51 past versions of the highlighters
  against the language as it was at the time, and dated each fault: when it appeared and when it
  was fixed. Some lived for hours, others for almost three weeks.
- **Half-typed code is where they break.** Forget one closing quote, and in two of the highlighters
  the colours of the rest of the file could flip, up to 3,093 words and symbols changing colour.
  In the others the damage stayed on the same line.
- **Copies fall behind silently.** Some editors ship a copy of a highlighter, or pin an older
  version. Those copies were up to a month out of date, while every project's own tests still passed.
- **Nine real faults, missed by the highlighters' own tests.** We reported or fixed each one; seven
  are fixed, and two are waiting in pull requests to the Zed and Helix editors.

## What is in this repository

Everything needed to check or repeat the work:

- `paper/`: the paper's source. `make` in `paper/` builds `main.pdf`; `make tables` regenerates
  every table, figure and number from the results.
- `results/`: the raw results behind every number in the paper.
- `harness/` and `oracle/`: the test harness, the compiler-based judge and the scripts for each
  experiment.
- `UPSTREAM.md`: the faults we found and where each was fixed.

### Reproducing the results

The harness expects the Plumlang repositories to be checked out next to this one.

    make oracle/oracle                            # build the judge from the compiler's lexer
    make setup                                    # install the highlighters' libraries
    harness/.venv/bin/python harness/current.py   # today's highlighters (RQ1)
    harness/.venv/bin/python harness/replay.py textmate   # history, one highlighter at a time (RQ2)
    harness/.venv/bin/python harness/cascade.py   # half-typed code (RQ3)
    harness/.venv/bin/python harness/minimise.py  # shrink every disagreement (RQ4)

Each script writes to `out/`; copy the files to `results/` and run `make tables all` in `paper/`.

## Related

- [Plumlang](https://github.com/plumlang/plumlang), the language and its compiler.
- [Static Types, Fast Bytecode](https://github.com/plumlang/paper-static-types), our first paper
  ([arXiv:2612.35530](https://arxiv.org/abs/2612.35530)).

## Licence

The harness, the oracle driver and the scripts are Apache-2.0 ([LICENSE](LICENSE)), as Plumlang is.
The raw results and generated tables are CC BY 4.0 ([LICENSE-DATA](LICENSE-DATA)). The paper's text
and figures are © 2027 the authors, distributed on arXiv under its non-exclusive licence.
