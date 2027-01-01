"""History replay: run every past version of a grammar over the corpus and track its faults.

View A (current): each grammar version against today's corpus and lexer. Shows how far each
version was from the language as it is now; syntax added later counts against it.
View B (contemporary): each grammar version against plumlang as it was on the last day the version
was current, just before the next grammar version (that commit's .plum files and lexer). Only these disagreements can be
faults of the grammar at the time. Versions older than the plumlang repository get view A only.

Output: out/replay-<highlighter>.json and out/replay-<highlighter>.md.
Usage: harness/.venv/bin/python harness/replay.py textmate
"""
import collections
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run  # noqa: E402

ORG, ROOT, OUT = run.ORG, run.ROOT, run.OUT
WORK = os.path.join(ROOT, "build", "replay")
PLUMLANG = os.path.join(ORG, "plumlang")

HIGHLIGHTERS = {
    # name: (repo, grammar paths over time)
    "textmate": ("branding", ["vscode/syntaxes/plum.tmLanguage.json", "syntaxes/plum.tmLanguage.json"]),
}


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, check=True).stdout


def versions(repo, paths):
    out = git(repo, "log", "--format=%H %cI %s", "--follow", "--name-only", "--", paths[0]).strip()
    vs = []
    lines = [l for l in out.splitlines() if l.strip()]
    for head, path in zip(lines[0::2], lines[1::2]):
        h, date, subject = head.split(" ", 2)
        vs.append({"commit": h, "date": date, "subject": subject, "path": path})
    return list(reversed(vs))


def plumlang_at(date):
    """plumlang's last main commit at `date`, its oracle and its corpus (or None if too early)."""
    c = git(PLUMLANG, "rev-list", "-1", f"--before={date}", "main").strip()
    if not c:
        return None
    d = os.path.join(WORK, "plumlang", c[:12])
    oracle = os.path.join(d, "oracle")
    if not os.path.exists(oracle):
        os.makedirs(d, exist_ok=True)
        arc = subprocess.run(["git", "-C", PLUMLANG, "archive", c], capture_output=True, check=True).stdout
        subprocess.run(["tar", "-x", "-C", d], input=arc, check=True)
        src = os.path.join(d, "src")
        import glob
        cfiles = sum((glob.glob(os.path.join(src, x, "*.c")) for x in ("lexer", "diag", "util")), [])
        r = subprocess.run(["cc", "-O1", "-std=c11", f"-I{src}", f"-I{d}/include",
                            os.path.join(ROOT, "oracle", "oracle.c"), *cfiles, "-lm", "-o", oracle],
                           capture_output=True, text=True)
        if r.returncode != 0 and "PlumComment" in r.stderr:
            r = subprocess.run(["cc", "-O1", "-std=c11", "-DNO_COMMENTS", f"-I{src}", f"-I{d}/include",
                                os.path.join(ROOT, "oracle", "oracle.c"), *cfiles, "-lm", "-o", oracle],
                               capture_output=True, text=True)
        if r.returncode != 0:
            print(f"  oracle at {c[:8]} failed to build:\n{r.stderr[:400]}", file=sys.stderr)
            return None
    files = []
    for dirpath, dirnames, filenames in os.walk(d):
        dirnames[:] = [x for x in dirnames if x not in ("node_modules", "build", ".git")]
        files += [os.path.join(dirpath, f) for f in filenames if f.endswith(".plum")]
    return {"commit": c, "oracle": oracle, "files": sorted(files), "root": d}


def reference(files, oracle):
    refs = {}
    for p in files:
        data = open(p, "rb").read()
        ref, kinds, alt = run.ref_classes(p, data, oracle)
        if ref is not None:
            refs[p] = (data, ref, kinds, alt)
    return refs


def compare(refs, got, root):
    st = {"bytes": 0, "diff": 0, "tokens": collections.Counter(), "examples": collections.defaultdict(list)}
    for p, (data, ref, kinds, alt) in refs.items():
        g = got[p]
        seen = set()
        for i, rc in enumerate(ref):
            if rc is run.IGNORE or g[i] is run.IGNORE:
                continue
            st["bytes"] += 1
            if rc != g[i] and alt[i] != g[i]:
                st["diff"] += 1
                kind, off = kinds[i]
                key = (kind, rc, g[i])
                if (off, key) in seen:
                    continue
                seen.add((off, key))
                st["tokens"][key] += 1
                if len(st["examples"][key]) < 3:
                    ls = data.rfind(b"\n", 0, off) + 1
                    le = data.find(b"\n", off)
                    line = data[ls:le if le >= 0 else len(data)].decode("utf-8", "replace").strip()
                    st["examples"][key].append(
                        f"{os.path.relpath(p, root)}:{data.count(b'\n', 0, off) + 1}: {line[:100]}")
    return st


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "textmate"
    repo_name, paths = HIGHLIGHTERS[name]
    repo = os.path.join(ORG, repo_name)
    vs = versions(repo, paths)
    os.makedirs(os.path.join(WORK, name), exist_ok=True)
    print(f"{name}: {len(vs)} versions", file=sys.stderr)

    current_files = run.corpus()
    current_refs = reference(current_files, run.ORACLE)
    results = []
    for idx, v in enumerate(vs):
        end = vs[idx + 1]["date"] if idx + 1 < len(vs) else None
        gpath = os.path.join(WORK, name, f"{v['commit'][:12]}.json")
        with open(gpath, "w") as f:
            f.write(git(repo, "show", f"{v['commit']}:{v['path']}"))
        row = {k: v[k] for k in ("commit", "date", "subject")}
        try:
            got = run.textmate_all(list(current_refs), gpath)
        except subprocess.CalledProcessError as e:
            row["error"] = e.stderr[-300:]
            results.append(row)
            print(f"  {v['commit'][:8]} {v['date'][:10]}: grammar failed to load", file=sys.stderr)
            continue
        a = compare(current_refs, got, ORG)
        row["A"] = summarise(a)
        then = plumlang_at(end or "now")
        if then and plumlang_at(v["date"]) is None and git(PLUMLANG, "rev-list", "-1", f"--before={v['date']}", "main").strip() == "":
            then = None  # the version predates the plumlang repository: no contemporary language
        if then:
            refs = reference(then["files"], then["oracle"])
            b = compare(refs, run.textmate_all(list(refs), gpath), then["root"])
            row["B"] = summarise(b)
            row["B"]["plumlang"] = then["commit"][:12]
            row["B"]["files"] = len(refs)
        results.append(row)
        msg = f"  {v['commit'][:8]} {v['date'][:10]}: A {row['A']['agreement']:.2%} ({row['A']['tokens']} tok)"
        if "B" in row:
            msg += f", B {row['B']['agreement']:.2%} ({row['B']['tokens']} tok, {row['B']['files']} files)"
        print(msg, file=sys.stderr)

    lifetimes = lifetimes_of(results, "B")
    os.makedirs(OUT, exist_ok=True)
    json.dump({"highlighter": name, "versions": results, "lifetimes_B": lifetimes},
              open(os.path.join(OUT, f"replay-{name}.json"), "w"), indent=1)
    write_md(name, results, lifetimes)


def summarise(st):
    return {"agreement": round(1 - st["diff"] / max(st["bytes"], 1), 5), "bytes": st["bytes"],
            "tokens": sum(st["tokens"].values()),
            "patterns": [{"ref_kind": k, "ref": r, "got": g, "tokens": n, "examples": st["examples"][(k, r, g)]}
                         for (k, r, g), n in st["tokens"].most_common()]}


def lifetimes_of(results, view):
    """For each disagreement pattern: the first and last version where it appears, and the fix."""
    rows = [r for r in results if view in r]
    life = {}
    for i, r in enumerate(rows):
        for p in r[view]["patterns"]:
            key = f"{p['ref_kind']} {p['ref']}->{p['got']}"
            e = life.setdefault(key, {"first": r["commit"][:8], "first_date": r["date"][:10],
                                      "example": p["examples"][0] if p["examples"] else "", "max_tokens": 0})
            e["last"] = r["commit"][:8]
            e["last_index"] = i
            e["max_tokens"] = max(e["max_tokens"], p["tokens"])
    for e in life.values():
        i = e.pop("last_index")
        if i + 1 < len(rows):
            e["fixed_by"] = f"{rows[i + 1]['commit'][:8]} {rows[i + 1]['date'][:10]} {rows[i + 1]['subject'][:60]}"
        else:
            e["fixed_by"] = None
    return life


def write_md(name, results, lifetimes):
    L = [f"# History replay: {name}", "",
         "A: against today's corpus and lexer. B: against plumlang as it was on the last day the version was current (just before the next grammar version; today for the latest).", "",
         "| version | date | subject | A agreement | A tokens | B agreement | B tokens | B files |",
         "|---|---|---|---|---|---|---|---|"]
    for r in results:
        if "error" in r:
            L.append(f"| {r['commit'][:8]} | {r['date'][:10]} | {r['subject'][:50]} | load error | | | | |")
            continue
        b = r.get("B")
        L.append(f"| {r['commit'][:8]} | {r['date'][:10]} | {r['subject'][:50].replace('|', '/')} | "
                 f"{r['A']['agreement']:.2%} | {r['A']['tokens']} | "
                 + (f"{b['agreement']:.2%} | {b['tokens']} | {b['files']} |" if b else "— | — | — |"))
    L += ["", "## Disagreement patterns in view B, with lifetimes", "",
          "| pattern | first seen | last seen | fixed by | max tokens | example |", "|---|---|---|---|---|---|"]
    for k, e in sorted(lifetimes.items(), key=lambda kv: -kv[1]["max_tokens"]):
        L.append(f"| {k} | {e['first']} {e['first_date']} | {e['last']} | {e['fixed_by'] or 'open'} | "
                 f"{e['max_tokens']} | `{e['example'].replace('|', '/')[:90]}` |")
    open(os.path.join(OUT, f"replay-{name}.md"), "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
