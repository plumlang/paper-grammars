# Error cascade

200 valid files, 1056 mutants (seed 7). Damage: tokens whose class changed, the edited token excluded; reach: lines from the edit to the farthest damaged token.

| highlighter | kind | edit | mutants | damaged tokens: median | mean | max | edits damaging other lines | median reach (lines) |
|---|---|---|---|---|---|---|---|---|
| textmate | regex | close | 381 | 0 | 0.07 | 4 | 0.5% | 0 |
| textmate | regex | quote | 276 | 2.0 | 4.37 | 50 | 8.0% | 0.0 |
| textmate | regex | stray | 399 | 0 | 0.03 | 4 | 0.0% | 0 |
| sublime | regex | close | 381 | 0 | 0.07 | 4 | 0.5% | 0 |
| sublime | regex | quote | 276 | 2.0 | 4.37 | 50 | 8.0% | 0.0 |
| sublime | regex | stray | 399 | 0 | 0.03 | 4 | 0.0% | 0 |
| hljs | regex | close | 381 | 0 | 0.04 | 2 | 0.0% | 0 |
| hljs | regex | quote | 276 | 2.0 | 4.15 | 50 | 1.5% | 0.0 |
| hljs | regex | stray | 399 | 0 | 0.03 | 4 | 0.0% | 0 |
| pygments | regex | close | 381 | 0 | 0.08 | 4 | 2.1% | 0 |
| pygments | regex | quote | 276 | 2.0 | 4.41 | 50 | 8.3% | 0.0 |
| pygments | regex | stray | 399 | 0 | 0.0 | 1 | 0.0% | 0 |
| emacs | regex | close | 381 | 0 | 0.02 | 8 | 0.0% | 0 |
| emacs | regex | quote | 276 | 2.0 | 15.42 | 1595 | 8.7% | 0.0 |
| emacs | regex | stray | 399 | 0 | 0.03 | 4 | 0.0% | 0 |
| treesitter | parser | close | 381 | 0 | 0.52 | 28 | 23.6% | 0 |
| treesitter | parser | quote | 276 | 1.0 | 3.21 | 134 | 37.0% | 0.0 |
| treesitter | parser | stray | 399 | 0 | 0.03 | 4 | 0.0% | 0 |
| zed | parser | close | 381 | 0 | 0.52 | 28 | 23.6% | 0 |
| zed | parser | quote | 276 | 1.0 | 3.21 | 134 | 37.0% | 0.0 |
| zed | parser | stray | 399 | 0 | 0.03 | 4 | 0.0% | 0 |
