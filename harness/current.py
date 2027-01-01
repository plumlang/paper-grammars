"""Every highlighter as shipped today, on today's corpus and lexer (the paper's RQ1 table).

Besides the seven replayed highlighters this measures the two copies that live elsewhere:
the JetBrains plugin's TextMate grammar (a copy of the VS Code one) and the Helix queries
(in the Helix PR), each at the commit given below. Raw agreement counts every class
difference; policy agreement applies the style policy in run.agrees.

Output: out/current.json and out/current.md.
Usage: harness/.venv/bin/python harness/current.py
"""
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay  # noqa: E402
import run  # noqa: E402

ORG, OUT, WORK = run.ORG, run.OUT, replay.WORK
HELIX = os.path.join(ORG, "forks", "helix")
# Helix: the queries first submitted (pinning tree-sitter-plum 4d17a58) and the port to 7a39b71.
HELIX_VERSIONS = {"helix (submitted)": "e8a62165", "helix (ported)": "94828253"}


def measure(refs, got):
    raw = diff = total = 0
    tokens, files = set(), set()
    for p, (data, ref, kinds, alt) in refs.items():
        g = got[p]
        for i, rc in enumerate(ref):
            if rc is run.IGNORE or g[i] is run.IGNORE:
                continue
            total += 1
            raw += rc != g[i]
            if not run.agrees(rc, alt[i], g[i]):
                diff += 1
                tokens.add((p, kinds[i][1]))
                files.add(p)
    return {"bytes": total, "raw_agreement": round(1 - raw / total, 6),
            "agreement": round(1 - diff / total, 6), "tokens": len(tokens), "files": len(files)}


def helix_backend(commit):
    d = os.path.join(WORK, "helix", commit)
    os.makedirs(d, exist_ok=True)
    toml = replay.git(HELIX, "show", f"{commit}:languages.toml")
    block = toml[toml.index('[[grammar]]\nname = "plum"'):]
    rev = block.split('rev = "')[1].split('"')[0]
    lib = replay.ts_build(rev, os.path.join(WORK, "ts-lib", rev[:12]))
    hl = os.path.join(d, "highlights.scm")
    with open(hl, "w") as f:
        f.write(replay.git(HELIX, "show", f"{commit}:runtime/queries/plum/highlights.scm"))
    ts, lib_handle = run.ts_load(lib, hl)
    replay.keep.append(lib_handle)
    return rev, lambda files: {p: run.treesitter_classes(open(p, "rb").read(), ts)[0] for p in files}


def main():
    refs = replay.reference(run.corpus(), run.ORACLE)
    rows = []
    for name, (repo_name, paths) in replay.HIGHLIGHTERS.items():
        repo = os.path.join(ORG, repo_name)
        v = replay.versions(repo, paths)[-1]
        got = replay.make_backend(name, repo, v)(list(refs))
        rows.append({"highlighter": name, "commit": v["commit"][:8], **measure(refs, got)})
        print(f"  {name}: {rows[-1]['agreement']:.4%}", file=sys.stderr)
    jb = os.path.join(ORG, "jetbrains-plum", "textmate/plum/syntaxes/plum.tmLanguage.json")
    head = subprocess.run(["git", "-C", os.path.dirname(jb), "log", "-1", "--format=%h"],
                          capture_output=True, text=True).stdout.strip()
    rows.append({"highlighter": "jetbrains", "commit": head, **measure(refs, run.textmate_all(list(refs), jb))})
    for name, commit in HELIX_VERSIONS.items():
        rev, backend = helix_backend(commit)
        rows.append({"highlighter": name, "commit": f"{commit} (grammar {rev[:7]})",
                     **measure(refs, backend(list(refs)))})
    for r in rows[-3:]:
        print(f"  {r['highlighter']}: {r['agreement']:.4%}", file=sys.stderr)
    os.makedirs(OUT, exist_ok=True)
    json.dump({"files": len(refs), "rows": rows}, open(os.path.join(OUT, "current.json"), "w"), indent=1)
    L = [f"# Highlighters as shipped ({len(refs)} files)", "",
         "| highlighter | commit | raw agreement | policy agreement | tokens | files |", "|---|---|---|---|---|---|"]
    L += [f"| {r['highlighter']} | {r['commit']} | {r['raw_agreement']:.2%} | {r['agreement']:.4%} | "
          f"{r['tokens']} | {r['files']} |" for r in rows]
    open(os.path.join(OUT, "current.md"), "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
