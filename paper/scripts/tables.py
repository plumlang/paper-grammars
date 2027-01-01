"""Regenerate the paper's tables and numbers from the harness results.

Reads ../results/ (committed harness output): current.json, summary.json, replay-*.json,
cascade-before.json, cascade.json and faults-*.json. Writes tables/*.tex.
Usage: python3 scripts/tables.py   (from paper/)
"""
import json
import os
import statistics

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
RES = os.path.join(os.path.dirname(PAPER), "results")
TAB = os.path.join(PAPER, "tables")

ORDER = ["textmate", "jetbrains", "sublime", "hljs", "pygments", "emacs", "treesitter", "zed", "helix"]
NAME = {"textmate": "VS Code", "jetbrains": "JetBrains", "sublime": "Sublime Text", "hljs": "highlight.js",
        "pygments": "Pygments", "emacs": "Emacs", "treesitter": "Tree-sitter", "zed": "Zed", "helix": "Helix"}
FORMALISM = {"textmate": "TextMate", "jetbrains": "TextMate (copy)", "sublime": "sublime-syntax",
             "hljs": "JS modes", "pygments": "regex lexer", "emacs": "font-lock",
             "treesitter": "GLR + query", "zed": "GLR + own query", "helix": "GLR + own query"}
ENGINE = {"textmate": "vscode-textmate", "jetbrains": "vscode-textmate", "sublime": "syntect",
          "hljs": "highlight.js 11", "pygments": "Pygments 2", "emacs": "emacs --batch",
          "treesitter": "py-tree-sitter", "zed": "py-tree-sitter", "helix": "py-tree-sitter"}
REPLAYED = ["textmate", "treesitter", "pygments", "hljs", "sublime", "zed", "emacs"]


def load(name):
    p = os.path.join(RES, name)
    return json.load(open(p)) if os.path.exists(p) else None


def pct(x, digits=2):
    return f"{100 * x:.{digits}f}\\%"


def write(name, text):
    with open(os.path.join(TAB, name), "w") as f:
        f.write(text)


def esc(s):
    return s.replace("\\", "\\textbackslash{}").replace("_", "\\_").replace("#", "\\#").replace("%", "\\%") \
            .replace("{", "\\{").replace("}", "\\}").replace("&", "\\&").replace("$", "\\$") \
            .replace("^", "\\^{}").replace("~", "\\~{}").replace("textbackslash\\{\\}", "textbackslash{}")


def replays():
    return {h: load(f"replay-{h}.json") for h in REPLAYED}


def highlighters_table(rep):
    rows = []
    for h in ORDER:
        n = len(rep[h]["versions"]) if h in rep and rep[h] else 1
        rows.append(f"{NAME[h]} & {FORMALISM[h]} & {ENGINE[h]} & {n} \\\\")
    write("highlighters.tex", r"""\begin{table}[t]
\centering
\caption{The nine highlighters, their formalisms, how the harness runs them, and the number of
grammar versions replayed.}
\label{tab:highlighters}
\small
\begin{tabular}{@{}llll@{}}
\toprule
Highlighter & Formalism & Run with & Versions \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}
\end{table}
""")


def current_table(cur):
    by = {}
    for r in cur["rows"]:
        h = r["highlighter"]
        key = "helix" if h == "helix (ported)" else ("helix-sub" if h.startswith("helix") else h)
        by[key] = r
    rows = []
    for h in ORDER:
        r = by[h]
        rows.append(f"{NAME[h]} & {pct(r['raw_agreement'])} & {pct(r['agreement'], 4)} & {r['tokens']} & {r['files']} \\\\")
        if h == "helix":
            s = by["helix-sub"]
            rows.append(f"\\quad as submitted & {pct(s['raw_agreement'])} & {pct(s['agreement'], 4)} & "
                        f"{s['tokens']} & {s['files']} \\\\")
    write("current.tex", r"""\begin{table}[t]
\centering
\caption{RQ1: agreement with the lexer of the highlighters as shipped, on """ + str(cur["files"]) + r""" files.
Raw counts every class difference; policy applies the style policy. Tokens and files disagree under
the policy. Helix is measured at the ported queries and as first submitted. JetBrains and Emacs include
fixes made during this study (\cref{tab:found}).}
\label{tab:current}
\small
\begin{tabular}{@{}lrrrr@{}}
\toprule
Highlighter & Raw & Policy & Tokens & Files \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}
\end{table}
""")
    return by


def replay_table(rep):
    rows = []
    for h in REPLAYED:
        vs = rep[h]["versions"]
        a = [v["A"]["agreement"] for v in vs if "A" in v]
        b = [v["B"]["agreement"] for v in vs if "B" in v]
        first = vs[0]["date"][5:10]
        rows.append(f"{NAME[h]} & {len(vs)} & {first} & {pct(min(a))}--{pct(max(a))} & "
                    + (f"{pct(min(b))}--{pct(max(b))}" if b else "--") + " \\\\")
    write("replay.tex", r"""\begin{table}[t]
\centering
\caption{RQ2: history replay. Agreement ranges over all versions; view A against today's language,
view B against the language on each version's last day. First: date of the first version (2026).}
\label{tab:replay}
\footnotesize
\setlength{\tabcolsep}{4pt}
\begin{tabular}{@{}lrlll@{}}
\toprule
Highlighter & Vers. & First & View A & View B \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}
\end{table}
""")


def textmate_plot(rep):
    pts_a, pts_b = [], []
    for i, v in enumerate(rep["textmate"]["versions"]):
        if "A" in v:
            pts_a.append(f"({i},{100 * v['A']['agreement']:.2f})")
        if "B" in v:
            pts_b.append(f"({i},{100 * v['B']['agreement']:.2f})")
    labels = ",".join(v["date"][5:10] for v in rep["textmate"]["versions"])
    write("textmate-plot.tex", r"""\begin{figure}[t]
\centering
\begin{tikzpicture}
\begin{axis}[width=\columnwidth, height=4.2cm, ymin=65, ymax=101, ylabel={Agreement (\%)},
  xtick=data, xticklabels={""" + labels + r"""}, x tick label style={rotate=60, font=\scriptsize},
  y tick label style={font=\scriptsize}, legend style={font=\scriptsize, at={(0.98,0.05)}, anchor=south east},
  grid=major, grid style={gray!25}]
\addplot+[mark=*, mark size=1.5pt, thick] coordinates {""" + " ".join(pts_a) + r"""};
\addplot+[mark=square*, mark size=1.5pt, thick, dashed] coordinates {""" + " ".join(pts_b) + r"""};
\legend{View A (today's language), View B (language at the time)}
\end{axis}
\end{tikzpicture}
\caption{The VS Code TextMate grammar over its 12 versions (dates of 2026). The first six predate the
compiler repository and have view A only.}
\label{fig:textmate}
\end{figure}
""")


def cascade_table(before, after):
    def row(h, d, tag=""):
        q, c = d["quote"], d["close"]
        return (f"{NAME[h]}{tag} & {q['median']:g} & {q['mean']:.1f} & {q['max']} & {pct(q['other_lines'], 1)} & "
                f"{q['median_reach']:g} & {c['mean']:.2f} & {pct(c['other_lines'], 1)} \\\\")
    rows = []
    for h in ["textmate", "sublime", "pygments", "hljs", "emacs", "treesitter", "zed"]:
        if h in before["results"]:
            tag = " (before)" if h in ("hljs", "emacs") else ""
            rows.append(row(h, summarise_cascade(before["results"][h]), tag))
        if after and h in ("hljs", "emacs") and h in after["results"]:
            rows.append(row(h, summarise_cascade(after["results"][h]), " (after)"))
    write("cascade.tex", r"""\begin{table*}[t]
\centering
\caption{RQ3: error cascade on """ + str(before["mutants"]) + r""" mutants of """ + str(before["files"]) + r""" files. Damage is
the number of other tokens whose class changed; reach is the distance in lines to the farthest. ``Before'' and
``after'' are the highlight.js and Emacs grammars before and after the fixes of \cref{sec:rq5}.}
\label{tab:cascade}
\small
\begin{tabular}{@{}lrrrrrrr@{}}
\toprule
& \multicolumn{5}{c}{Closing quote deleted} & \multicolumn{2}{c}{Closing bracket deleted} \\
\cmidrule(lr){2-6}\cmidrule(l){7-8}
Highlighter & Median & Mean & Max & Other lines & Reach & Mean & Other lines \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}
\end{table*}
""")


def summarise_cascade(per_edit):
    """cascade.json stores per-edit summaries already; pass them through with uniform keys."""
    out = {}
    for edit, s in per_edit.items():
        out[edit] = {"median": s["median"], "mean": s["mean"], "max": s["max"],
                     "other_lines": s["other_lines"], "median_reach": s["median_reach"]}
    return out


def clusters(faults):
    """As harness/minimise.py: programs with the same lifetime and class pair."""
    groups = {}
    for f in faults:
        groups.setdefault((tuple(f["versions_present"]), f["ref"], f["got"]), []).append(f)
    return [{"present": list(k[0]), "fixed_by": fs[0]["fixed_by"], "open": fs[0]["open"]}
            for k, fs in groups.items()]


def faults_table():
    rows, total = [], {}
    for h in REPLAYED:
        f = load(f"faults-{h}.json")
        if not f:
            continue
        cl = f.get("clusters") or clusters(f["faults"])
        fixed = sum(1 for c in cl if c["fixed_by"])
        openc = sum(1 for c in cl if c["open"])
        lost = sum(1 for c in cl if not c["present"])
        cases = sum(x["cases"] for x in f["faults"])
        total[h] = (cases, len(f["faults"]), len(cl), fixed, openc, lost)
        rows.append(f"{NAME[h]} & {cases} & {len(f['faults'])} & {len(cl)} & {fixed} & {openc} & {lost} \\\\")
    write("faults.tex", r"""\begin{table}[t]
\centering
\caption{RQ4: minimisation. Cases are disagreeing tokens in view B; programs are distinct reduced
signatures; classes group programs by class pair and lifetime. Fixed and open classes by their
last version; ``lost'' classes no longer reproduce once reduced.}
\label{tab:faults}
\small
\begin{tabular}{@{}lrrrrrr@{}}
\toprule
Highlighter & Cases & Progr. & Classes & Fixed & Open & Lost \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}
\end{table}
""")
    return total


def lifetime_figure(rep):
    """Fault classes as bars from their first version to the version that fixes them."""
    import datetime
    day0 = datetime.date(2026, 11, 15)
    end = (datetime.date(2027, 1, 1) - day0).days
    day = lambda iso: (datetime.date.fromisoformat(iso[:10]) - day0).days
    W, BAR, PAD = 6.2, 0.19, 0.16           # cm: plot width, bar pitch, lane padding
    x = lambda d: f"{W * d / end:.3f}"
    L, y = [], 0.0
    for h in REPLAYED:
        f = load(f"faults-{h}.json")
        if not f:
            continue
        date = {v["commit"][:8]: v["date"] for v in rep[h]["versions"]}
        spans = {}
        for c in f.get("clusters") or clusters(f["faults"]):
            if not c["present"]:
                continue
            s = min(day(date[v[:8]]) for v in c["present"])
            e = day(date[c["fixed_by"][:8]]) if c["fixed_by"] else None
            spans[(s, e)] = spans.get((s, e), 0) + c.get("faults", 1)
        order = sorted(spans.items(), key=lambda t: (t[0][0], t[0][1] if t[0][1] is not None else 999))
        top = y
        for k, ((s, e), n) in enumerate(order):
            yy = top - PAD - k * BAR
            if e is None:
                L.append(f"\\draw[openbar, -{{Stealth[length=3pt]}}] ({x(s)},{yy:.3f}) -- ({W + 0.12:.3f},{yy:.3f});")
                L.append(f"\\node[lbl] at ({W + 0.14:.3f},{yy:.3f}) {{{n}}};")
            else:
                e2 = max(e, s + 0.35)      # same-day fixes still get a visible mark
                L.append(f"\\draw[fixedbar] ({x(s)},{yy:.3f}) -- ({x(e2)},{yy:.3f});")
                L.append(f"\\node[lbl] at ({x(e2)},{yy:.3f}) {{{n}}};")
        y = top - 2 * PAD - (len(order) - 1) * BAR
        L.append(f"\\node[anchor=east, font=\\scriptsize] at (-0.08,{(top + y) / 2:.3f}) {{{NAME[h]}}};")
        L.append(f"\\draw[gray!35] (0,{y:.3f}) -- ({W},{y:.3f});")
    ticks = [("11-15", 0), ("11-24", 9), ("12-01", 16), ("12-13", 28), ("01-01", end)]
    for lab, d in ticks:
        L.append(f"\\draw[gray!45, densely dotted] ({x(d)},0.05) -- ({x(d)},{y:.3f});")
        L.append(f"\\node[font=\\scriptsize, anchor=north] at ({x(d)},{y - 0.02:.3f}) {{{lab}}};")
    write("lifetimes.tex", r"""\begin{figure}[t]
\centering
\begin{tikzpicture}[fixedbar/.style={line width=3pt, black!65}, openbar/.style={line width=3pt, red!70!black},
  lbl/.style={font=\tiny, anchor=west, inner sep=1.2pt}]
""" + "\n".join(L) + r"""
\end{tikzpicture}
\caption{Fault lifetimes in view B (dates of 2026--27). Each bar is a set of fault classes with the
same lifetime, from the first version that shows it to the version that fixes it; the number is the
count of reduced programs. Red arrows are still open on 1 January 2027. Several grammar versions
often share a day, so same-day lifetimes are drawn as short marks.}
\label{fig:lifetimes}
\end{figure}
""")


def numbers(cur, summ, before, mins=None):
    c = summ["corpus"]
    macros = {
        "CorpusFiles": f"{c['files']:,}", "CorpusAll": f"{c['files'] + c['lex_errors']:,}",
        "CorpusLines": f"{c['lines']:,}", "CorpusBytes": f"{c['bytes'] / 1e6:.2f}\\,M",
        "CorpusLexErrors": str(c["lex_errors"]), "CorpusParseErrors": str(c["ts_parse_errors"]),
        "CascadeFiles": str(before["files"]), "CascadeSeed": str(before["seed"]),
        "CascadeMutants": f"{before['mutants']:,}",
        "VersionsTotal": str(sum(len(load(f"replay-{h}.json")["versions"]) for h in REPLAYED)),
    }
    if mins:
        for k, v in zip(("MinCases", "MinPrograms", "MinClasses", "MinFixed", "MinOpen", "MinLost"),
                        map(sum, zip(*mins.values()))):
            macros[k] = f"{v:,}"
    write("numbers.tex", "".join(f"\\newcommand{{\\{k}}}{{{v}\\xspace}}\n" for k, v in macros.items()))


def main():
    os.makedirs(TAB, exist_ok=True)
    rep = replays()
    cur = load("current.json")
    summ = load("summary.json")
    before = load("cascade-before.json")
    after = load("cascade.json")
    highlighters_table(rep)
    current_table(cur)
    replay_table(rep)
    textmate_plot(rep)
    cascade_table(before, after)
    mins = faults_table()
    lifetime_figure(rep)
    numbers(cur, summ, before, mins)
    print("tables written to", TAB)


if __name__ == "__main__":
    main()
