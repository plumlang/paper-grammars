"""Minimise every historical disagreement to a small program, dedupe, and date each fault exactly.

For each highlighter and each of its versions (view B: plumlang as on the version's last day),
every disagreeing token is a case. Cases are reduced line by line (delta debugging, all cases in
lockstep so each round is one backend call per version): a reduction is kept if the program
still lexes and the same token still gets the same wrong class. The reduced programs are
normalised (identifiers -> x, numbers -> 0) into fault signatures. Every signature's program is
then run through every version of its highlighter, which gives each fault's exact lifetime.

Output: out/faults-<highlighter>.json and out/faults.md (all highlighters run).
Usage: harness/.venv/bin/python harness/minimise.py [highlighter ...] [--cap N]
"""
import collections
import json
import os
import re
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay  # noqa: E402
import run  # noqa: E402

ORG, ROOT, OUT = run.ORG, run.ROOT, run.OUT
MIN = os.path.join(ROOT, "build", "min")


def lexes(path, oracle):
    return subprocess.run([oracle, path], capture_output=True).returncode == 0


def target_class(data, off, oracle, path, backend_out):
    """(ref class, got class) at byte `off`, or None."""
    ref, kinds, alt = run.ref_classes(path, data, oracle)
    if ref is None or off >= len(ref) or ref[off] is None:
        return None
    g = backend_out[path][off]
    if g is None or run.agrees(ref[off], alt[off], g):
        return None
    return kinds[off][0], ref[off], g


class Case:
    def __init__(self, hl, vi, path, off, key, oracle):
        self.hl, self.vi, self.key, self.oracle = hl, vi, key, oracle
        data = open(path, "rb").read()
        self.lines = data.splitlines(keepends=True)
        starts, pos = [], 0
        for ln in self.lines:
            starts.append(pos)
            pos += len(ln)
        self.t = max(i for i, s in enumerate(starts) if s <= off)
        self.col = off - starts[self.t]
        self.k = max(1, len(self.lines) // 2)
        self.done = False
        self.src = os.path.relpath(path, ORG)

    def program(self, lines=None, t=None):
        lines = self.lines if lines is None else lines
        t = self.t if t is None else t
        data = b"".join(lines)
        return data, sum(len(x) for x in lines[:t]) + self.col

    def candidates(self):
        """Removals of chunks of k lines, the target line always kept."""
        out = []
        n = len(self.lines)
        for i in range(0, n, self.k):
            keep = [j for j in range(n) if not (i <= j < i + self.k) or j == self.t]
            if len(keep) < n:
                out.append(keep)
        return out


def reduce_all(cases, backends, workdir):
    rnd = 0
    while any(not c.done for c in cases):
        rnd += 1
        batch = collections.defaultdict(list)  # vi -> [(case, keep, path)]
        rd = os.path.join(workdir, f"r{rnd}")
        os.makedirs(rd, exist_ok=True)
        for ci, c in enumerate(cases):
            if c.done:
                continue
            for qi, keep in enumerate(c.candidates()):
                lines = [c.lines[j] for j in keep]
                t = keep.index(c.t)
                data, off = c.program(lines, t)
                p = os.path.join(rd, f"{ci}-{qi}.plum")
                open(p, "wb").write(data)
                if lexes(p, c.oracle):
                    batch[c.vi].append((c, lines, t, p, data, off))
        results = {}
        for vi, items in batch.items():
            out = backends[vi]([it[3] for it in items])
            for c, lines, t, p, data, off in items:
                if id(c) in results:
                    continue
                if target_class(data, off, c.oracle, p, out) == c.key:
                    results[id(c)] = (lines, t)
        for c in cases:
            if c.done:
                continue
            if id(c) in results:
                c.lines, c.t = results[id(c)]
                c.k = min(c.k, max(1, len(c.lines) // 2))
            elif c.k > 1:
                c.k //= 2
            else:
                c.done = True
        shutil.rmtree(rd, ignore_errors=True)
        print(f"  round {rnd}: {sum(not c.done for c in cases)} cases still reducing", file=sys.stderr)


def signature(data, oracle, path):
    """Identifiers -> x, numbers -> 0, whitespace runs -> one space; strings and comments kept."""
    r = subprocess.run([oracle, path], capture_output=True, text=True)
    repl = []
    for line in r.stdout.splitlines():
        off, n, kind = line.split()
        if kind == "IDENT":
            repl.append((int(off), int(n), b"x"))
        elif kind in ("INT", "FLOAT"):
            repl.append((int(off), int(n), b"0"))
    out, pos = b"", 0
    for off, n, s in sorted(repl):
        out += data[pos:off] + s
        pos = off + n
    out += data[pos:]
    return re.sub(rb"[ \t]+", b" ", out).strip().decode("utf-8", "replace")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    cap = int(sys.argv[sys.argv.index("--cap") + 1]) if "--cap" in sys.argv else 12
    names = [a for a in args if a in replay.HIGHLIGHTERS] or list(replay.HIGHLIGHTERS)
    all_faults = {}
    for hl in names:
        repo_name, paths = replay.HIGHLIGHTERS[hl]
        repo = os.path.join(ORG, repo_name)
        vs = replay.versions(repo, paths)
        backends, oracles, cases = {}, {}, []
        for vi, v in enumerate(vs):
            end = vs[vi + 1]["date"] if vi + 1 < len(vs) else "now"
            if not git_has_plumlang(v["date"]):
                continue
            try:
                backends[vi] = replay.make_backend(hl, repo, v)
            except Exception:  # noqa: BLE001 - versions that can't load were reported by replay.py
                continue
            then = replay.plumlang_at(end)
            if then is None:
                continue
            oracles[vi] = then["oracle"]
            refs = replay.reference(then["files"], then["oracle"])
            got = backends[vi](list(refs))
            per_key, seen_lines = collections.Counter(), set()
            for p, (data, ref, kinds, alt) in refs.items():
                g = got[p]
                seen_tok = set()
                for i, rc in enumerate(ref):
                    if rc is None or g[i] is None or run.agrees(rc, alt[i], g[i]):
                        continue
                    kind, off = kinds[i]
                    key = (kind, rc, g[i])
                    if (off, key) in seen_tok:
                        continue
                    seen_tok.add((off, key))
                    ls = data.rfind(b"\n", 0, off) + 1
                    le = data.find(b"\n", off)
                    line = data[ls:le if le >= 0 else len(data)]
                    if (key, line) in seen_lines or per_key[key] >= cap:
                        continue
                    seen_lines.add((key, line))
                    per_key[key] += 1
                    # the byte that disagrees, not the token start: a token can be half right
                    cases.append(Case(hl, vi, p, i, key, then["oracle"]))
        print(f"{hl}: {len(cases)} cases over {len(backends)} versions", file=sys.stderr)
        if not cases:
            continue
        reduce_all(cases, backends, os.path.join(MIN, hl))

        # signatures
        sigs = {}
        sd = os.path.join(MIN, hl, "sig")
        os.makedirs(sd, exist_ok=True)
        for ci, c in enumerate(cases):
            data, off = c.program()
            p = os.path.join(sd, f"{ci}.plum")
            open(p, "wb").write(data)
            s = signature(data, c.oracle, p)
            e = sigs.setdefault((s, c.key), {"program": data.decode("utf-8", "replace"), "path": p, "off": off,
                                             "oracle": c.oracle, "key": list(c.key), "cases": 0,
                                             "sources": []})
            e["cases"] += 1
            if len(e["sources"]) < 3:
                e["sources"].append(f"{c.src} (version {vs[c.vi]['commit'][:8]})")
        # lifetimes: run every signature program through every version
        for vi, be in backends.items():
            items = list(sigs.values())
            out = be([e["path"] for e in items])
            for e in items:
                data = open(e["path"], "rb").read()
                present = target_class(data, e["off"], e["oracle"], e["path"], out) == tuple(e["key"])
                e.setdefault("present", {})[vs[vi]["commit"][:8]] = present
        faults = []
        order = [vs[vi]["commit"][:8] for vi in sorted(backends)]
        for (s, key), e in sigs.items():
            pres = [k for k in order if e["present"].get(k)]
            first = pres[0] if pres else None
            after = order[order.index(pres[-1]) + 1:] if pres else []
            fixed = after[0] if after else None
            faults.append({"signature": s, "ref_kind": key[0], "ref": key[1], "got": key[2], "cases": e["cases"],
                           "program": e["program"], "sources": e["sources"], "versions_present": pres,
                           "first": first, "fixed_by": fixed, "open": bool(pres) and pres[-1] == order[-1]})
        faults.sort(key=lambda f: (-f["cases"]))
        all_faults[hl] = {"versions": order, "faults": faults}
        json.dump(all_faults[hl], open(os.path.join(OUT, f"faults-{hl}.json"), "w"), indent=1)
        print(f"{hl}: {len(cases)} cases -> {len(faults)} distinct faults "
              f"({sum(f['open'] for f in faults)} open)", file=sys.stderr)
    # The report covers every highlighter with saved results, so one highlighter can be rerun alone.
    for hl in replay.HIGHLIGHTERS:
        p = os.path.join(OUT, f"faults-{hl}.json")
        if hl not in all_faults and os.path.exists(p):
            all_faults[hl] = json.load(open(p))
    write_md(all_faults)


def git_has_plumlang(date):
    return bool(replay.git(replay.PLUMLANG, "rev-list", "-1", f"--before={date}", "main").strip())


def clusters(faults):
    """Faults with the same lifetime and the same class pair: most likely one cause."""
    groups = collections.defaultdict(list)
    for f in faults:
        groups[(tuple(f["versions_present"]), f["ref"], f["got"])].append(f)
    out = []
    for (pres, ref, got), fs in groups.items():
        fs.sort(key=lambda f: len(f["program"]))
        out.append({"present": list(pres), "ref": ref, "got": got, "faults": len(fs),
                    "cases": sum(f["cases"] for f in fs), "tokens": sorted({f["ref_kind"] for f in fs}),
                    "example": fs[0]["program"], "fixed_by": fs[0]["fixed_by"], "open": fs[0]["open"]})
    out.sort(key=lambda c: -c["cases"])
    return out


def write_md(all_faults):
    L = ["# Minimised faults", "",
         "Each row is one distinct fault: a reduced program (identifiers shown as x, numbers as 0) on which "
         "the highlighter gives a token the wrong class. *Present in* lists the versions that still get it "
         "wrong, from running the program through every version.", ""]
    for hl, d in all_faults.items():
        fs = d["faults"]
        cl = clusters(fs)
        d["clusters"] = cl
        L += [f"## {hl}", "", f"{len(fs)} reduced programs in {len(cl)} clusters (same lifetime, same class "
              f"pair); versions: " + ", ".join(d["versions"]), "",
              "| cluster | ref→got | programs (cases) | tokens | present in | fixed by | shortest program |",
              "|---|---|---|---|---|---|---|"]
        for i, c in enumerate(cl, 1):
            prog = c["example"].strip().replace("\n", " ⏎ ").replace("|", "\\|")
            if len(prog) > 100:
                prog = prog[:97] + "..."
            toks = ", ".join(c["tokens"][:6]) + (" ..." if len(c["tokens"]) > 6 else "")
            pres = ", ".join(c["present"]) or "(none)"
            L.append(f"| {i} | {c['ref']}→{c['got']} | {c['faults']} ({c['cases']}) | {toks} | {pres} | "
                     f"{c['fixed_by'] or ('**open**' if c['open'] else '—')} | `{prog}` |")
        L += ["", "<details><summary>All reduced programs</summary>", "",
              "| token | ref→got | cases | present in | fixed by | program |", "|---|---|---|---|---|---|"]
        for f in fs:
            prog = f["program"].strip().replace("\n", " ⏎ ").replace("|", "\\|")
            if len(prog) > 110:
                prog = prog[:107] + "..."
            pres = ", ".join(f["versions_present"]) or "(none: context lost in reduction)"
            L.append(f"| {f['ref_kind']} | {f['ref']}→{f['got']} | {f['cases']} | {pres} | "
                     f"{f['fixed_by'] or ('**open**' if f['open'] else '—')} | `{prog}` |")
        L += ["", "</details>", ""]
        json.dump(d, open(os.path.join(OUT, f"faults-{hl}.json"), "w"), indent=1)
    open(os.path.join(OUT, "faults.md"), "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
