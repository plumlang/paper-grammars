"""Error cascade: how far does one local edit damage each highlighter's output?

Editors highlight half-written code. We simulate three typing states on valid corpus files:
  close   - delete one closing bracket `)`, `]` or `}`
  quote   - delete the closing quote of a one-line string (an unterminated string)
  stray   - insert a character the language doesn't use (`$`) before a token
For every mutant, each highlighter's classes on the mutant are compared with its own classes on
the original file (bytes after the edit shifted by the edit's length). A token is damaged if any
of its bytes changed class, the edited token excluded. No reference is involved: this measures a
highlighter's stability, not its correctness.

Output: out/cascade.json and out/cascade.md.
Usage: harness/.venv/bin/python harness/cascade.py [files-to-sample] [seed]
"""
import collections
import json
import os
import random
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay  # noqa: E402
import run  # noqa: E402

ORG, ROOT, OUT = run.ORG, run.ROOT, run.OUT
MUT = os.path.join(ROOT, "build", "mutants")
CLOSERS = {"RPAREN", "RBRACKET", "RBRACE"}


def tokens_of(path, oracle=run.ORACLE):
    import subprocess
    r = subprocess.run([oracle, path], capture_output=True, text=True)
    if r.returncode:
        return None
    toks = []
    for line in r.stdout.splitlines():
        off, n, kind = line.split()
        if kind not in ("NEWLINE", "EOF"):
            toks.append((int(off), int(n), kind))
    return toks


def mutants(data, toks, rng, per_kind=2):
    """(kind, edit_offset, removed_length, inserted_bytes, edited_token_index)."""
    out = []
    closers = [i for i, t in enumerate(toks) if t[2] in CLOSERS]
    strings = [i for i, t in enumerate(toks)
               if t[2] == "STRING" and data[t[0]:t[0] + 1] == b'"' and data[t[0]:t[0] + 3] != b'"""'
               and b"\n" not in data[t[0]:t[0] + t[1]] and data[t[0] + t[1] - 1:t[0] + t[1]] == b'"']
    for i in rng.sample(closers, min(per_kind, len(closers))):
        out.append(("close", toks[i][0], toks[i][1], b"", i))
    for i in rng.sample(strings, min(per_kind, len(strings))):
        off, n, _ = toks[i]
        out.append(("quote", off + n - 1, 1, b"", i))
    for i in rng.sample(range(len(toks)), min(per_kind, len(toks))):
        out.append(("stray", toks[i][0], 0, b"$", i))
    return out


def backends():
    d = os.path.join(ROOT, "build", "cascade")
    os.makedirs(d, exist_ok=True)
    zed_rev = [l.split('"')[1] for l in open(os.path.join(ORG, "zed-plum/extension.toml"))
               if l.strip().startswith("rev")][0]
    zed_ts, lib = run.ts_load(replay.ts_build(zed_rev, os.path.join(replay.WORK, "ts-lib", zed_rev[:12])),
                              os.path.join(ORG, "zed-plum/languages/plum/highlights.scm"))
    replay.keep.append(lib)
    return {
        "textmate": lambda fs: run.textmate_all(fs, os.path.join(ORG, "branding/vscode/syntaxes/plum.tmLanguage.json")),
        "sublime": lambda fs: run.sublime_all(fs, os.path.join(ORG, "sublime-plum/Plumlang.sublime-syntax")),
        "hljs": lambda fs: run.hljs_all(fs, os.path.join(ORG, "highlightjs-plum/src/languages/plum.js")),
        "pygments": lambda fs: {p: run.pygments_classes(open(p, "rb").read()) for p in fs},
        "emacs": lambda fs: run.emacs_all(fs, os.path.join(ORG, "plum-mode/plum-mode.el")),
        "treesitter": lambda fs: {p: run.treesitter_classes(open(p, "rb").read())[0] for p in fs},
        "zed": lambda fs: {p: run.treesitter_classes(open(p, "rb").read(), zed_ts)[0] for p in fs},
    }


KIND_OF = {"textmate": "regex", "sublime": "regex", "hljs": "regex", "pygments": "regex", "emacs": "regex",
           "treesitter": "parser", "zed": "parser"}


def main():
    n_files = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    rng = random.Random(seed)
    files = [f for f in run.corpus()]
    rng.shuffle(files)
    os.makedirs(MUT, exist_ok=True)
    originals, cases = [], []
    for p in files:
        if len(originals) >= n_files:
            break
        data = open(p, "rb").read()
        toks = tokens_of(p)
        if not toks:
            continue
        originals.append(p)
        for j, (kind, off, rem, ins, ti) in enumerate(mutants(data, toks, rng)):
            m = data[:off] + ins + data[off + rem:]
            mp = os.path.join(MUT, f"{len(originals):04d}-{j}-{kind}.plum")
            open(mp, "wb").write(m)
            cases.append({"orig": p, "mutant": mp, "kind": kind, "off": off, "delta": len(ins) - rem,
                          "rem": rem, "ti": ti, "toks": toks, "data": data})
    print(f"{len(originals)} files, {len(cases)} mutants", file=sys.stderr)

    results = collections.defaultdict(lambda: collections.defaultdict(list))
    for name, fn in backends().items():
        got_o = fn(originals)
        got_m = fn([c["mutant"] for c in cases])
        for c in cases:
            go, gm, data, toks = got_o[c["orig"]], got_m[c["mutant"]], c["data"], c["toks"]
            off, delta, rem = c["off"], c["delta"], c["rem"]
            damaged, far_lines = 0, 0
            edit_line = data.count(b"\n", 0, off)
            for ti, (t_off, t_n, _k) in enumerate(toks):
                if ti == c["ti"]:
                    continue
                if t_off < off:
                    idx = range(t_off, t_off + t_n)
                    shift = 0
                elif t_off >= off + rem:
                    idx = range(t_off, t_off + t_n)
                    shift = delta
                else:
                    continue
                if any(go[i] != gm[i + shift] for i in idx if data[i:i + 1] not in (b" ", b"\t", b"\n")):
                    damaged += 1
                    far_lines = max(far_lines, data.count(b"\n", 0, t_off) - edit_line)
            results[name][c["kind"]].append((damaged, far_lines))
        print(f"  {name} done", file=sys.stderr)

    summary = {}
    L = ["# Error cascade", "",
         f"{len(originals)} valid files, {len(cases)} mutants (seed {seed}). Damage: tokens whose class "
         "changed, the edited token excluded; reach: lines from the edit to the farthest damaged token.", "",
         "| highlighter | kind | edit | mutants | damaged tokens: median | mean | max | "
         "edits damaging other lines | median reach (lines) |",
         "|---|---|---|---|---|---|---|---|---|"]
    for name, by_kind in results.items():
        summary[name] = {}
        for kind, vals in sorted(by_kind.items()):
            dmg = [d for d, _ in vals]
            reach = [r for _, r in vals]
            other = sum(1 for r in reach if r > 0) / len(vals)
            summary[name][kind] = {"mutants": len(vals), "median": statistics.median(dmg),
                                   "mean": round(statistics.mean(dmg), 2), "max": max(dmg),
                                   "other_lines": round(other, 4), "median_reach": statistics.median(reach)}
            s = summary[name][kind]
            L.append(f"| {name} | {KIND_OF[name]} | {kind} | {s['mutants']} | {s['median']} | {s['mean']} | "
                     f"{s['max']} | {s['other_lines']:.1%} | {s['median_reach']} |")
    os.makedirs(OUT, exist_ok=True)
    json.dump({"seed": seed, "files": len(originals), "mutants": len(cases), "results": summary},
              open(os.path.join(OUT, "cascade.json"), "w"), indent=1)
    open(os.path.join(OUT, "cascade.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L), file=sys.stderr)


if __name__ == "__main__":
    main()
