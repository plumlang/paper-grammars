"""Feasibility spike: compare highlighters with the reference lexer, byte by byte.

Every non-space byte of every corpus file gets one coarse lexical class from the reference lexer
(oracle/oracle) and from each highlighter: keyword, number, string, comment or plain. Bytes the
reference leaves unclassified (spaces, the braces that open and close an interpolation, the `:`
before a format) are ignored. Output: out/summary.json and out/report.md.

Usage: harness/.venv/bin/python harness/run.py
"""
import collections
import hashlib
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ORG = os.path.dirname(ROOT)
ORACLE = os.path.join(ROOT, "oracle", "oracle")
OUT = os.path.join(ROOT, "out")
CORPUS_DIRS = ["plumlang", "programs", "packages", "registry", "template"]
KEYWORDS = set(open(os.path.join(ORG, "plumlang/tests/highlight/keywords.txt")).read().split())
CLASSES = ["keyword", "number", "string", "comment", "plain", "error"]
IGNORE = None
# Style policy: places where highlighters legitimately choose between two classes. A highlighter
# that picks either is counted as agreeing; both numbers (raw and with policy) are reported.
WORD_OPERATORS = {"AND", "OR", "NOT", "IN", "IS", "AS"}
BUILTIN_NAMES = {b"self", b"super", b"int", b"float", b"bool", b"str", b"byte", b"list", b"map", b"set",
                 b"Json", b"Channel", b"_", b"step", b"foreign"}


# ---------------------------------------------------------------- corpus

def corpus():
    seen, files = set(), []
    for d in CORPUS_DIRS:
        for dirpath, dirnames, filenames in os.walk(os.path.join(ORG, d)):
            dirnames[:] = [x for x in dirnames if x not in ("node_modules", "build", ".git", "out")]
            for f in sorted(filenames):
                if f.endswith(".plum"):
                    p = os.path.join(dirpath, f)
                    h = hashlib.sha1(open(p, "rb").read()).hexdigest()
                    if h not in seen:
                        seen.add(h)
                        files.append(p)
    return sorted(files)


# ---------------------------------------------------------------- reference

def ref_classes(path, data, oracle=ORACLE):
    r = subprocess.run([oracle, path], capture_output=True, text=True)
    if r.returncode != 0:
        return None, None, None
    cls = [IGNORE] * len(data)
    kinds = [None] * len(data)
    for line in r.stdout.splitlines():
        off, n, kind = line.split()
        off, n = int(off), int(n)
        if kind in ("NEWLINE", "EOF"):
            continue
        if kind.lower() in KEYWORDS or kind.lower().encode() == data[off:off + n]:
            c = "keyword"
        elif kind in ("INT", "FLOAT"):
            c = "number"
        elif kind.startswith("STRING") or kind.startswith("FORMAT"):
            c = "string"
        elif kind.endswith("COMMENT"):
            c = "comment"
        else:
            c = "plain"
        for i in range(off, off + n):
            cls[i] = c
            kinds[i] = (kind, off)
        if c == "string":  # interpolation braces belong to no class
            # a lone `{` ending or `}` starting a string or format piece is an interpolation
            # delimiter (a literal brace inside text is doubled, or part of a raw string)
            if kind != "STRING" and data[off + n - 1:off + n] == b"{":
                cls[off + n - 1] = IGNORE
            if kind != "STRING" and data[off:off + 1] == b"}":
                cls[off] = IGNORE
    for i, b in enumerate(data):
        if b in b" \t\r\n":
            cls[i] = IGNORE
    alt = [None] * len(data)
    for line in r.stdout.splitlines():
        off, n, kind = line.split()
        off, n = int(off), int(n)
        word = data[off:off + n]
        if kind in WORD_OPERATORS or word in BUILTIN_NAMES:
            for i in range(off, off + n):
                alt[i] = "plain" if cls[i] == "keyword" else "keyword"
    # module paths after `seed` (up to `{`, `as` or the end of the line) may be shown as strings
    pos = 0
    for raw in data.split(b"\n"):
        st = raw.lstrip()
        if st.startswith(b"seed ") and (st[5:6] in (b".", b"/") or b"/" in st):
            start = pos + (len(raw) - len(st)) + 5
            end = pos + len(raw)
            for stop in (b" {", b" as "):
                k = raw.find(stop)
                if k >= 0:
                    end = min(end, pos + k)
            for i in range(start, end):
                if cls[i] is not IGNORE:
                    alt[i] = "string"
        pos += len(raw) + 1
    return cls, kinds, alt


# ---------------------------------------------------------------- pygments

def pygments_classes(data, PlumLexer=None):
    from pygments.token import Comment, Error, Keyword, Number, Operator, String
    if PlumLexer is None:
        from pygments_plum import PlumLexer
    text = data.decode("utf-8")
    byte_at = []
    for ch in text:
        byte_at.append(len(ch.encode("utf-8")))
    offs = [0]
    for n in byte_at:
        offs.append(offs[-1] + n)
    lexer = PlumLexer(stripnl=False, stripall=False, ensurenl=False)
    cls = ["plain"] * len(data)
    for pos, ttype, val in lexer.get_tokens_unprocessed(text):
        if ttype in Comment or ttype in String.Doc:
            c = "comment"
        elif ttype in String.Interpol:
            c = IGNORE
        elif ttype in String:
            c = "string"
        elif ttype in Number:
            c = "number"
        elif ttype in Operator.Word or ttype in Keyword:
            c = "keyword"
        elif ttype in Error:
            c = "error"
        else:
            c = "plain"
        for i in range(offs[pos], offs[pos + len(val)]):
            cls[i] = c
    return cls


# ---------------------------------------------------------------- tree-sitter

_TS = None

def ts_load(lib_path, highlights_path):
    """A parser and highlight query from a compiled grammar library (for past versions)."""
    import ctypes
    from tree_sitter import Language, Parser, Query, QueryCursor
    lib = ctypes.cdll.LoadLibrary(lib_path)
    lib.tree_sitter_plum.restype = ctypes.c_void_p
    lang = Language(lib.tree_sitter_plum())
    q = Query(lang, open(highlights_path).read())
    return (Parser(lang), q, QueryCursor), lib


def ts_setup():
    global _TS
    if _TS is None:
        import tree_sitter_plum
        from tree_sitter import Language, Parser, Query, QueryCursor
        lang = Language(tree_sitter_plum.language())
        q = Query(lang, open(os.path.join(ORG, "tree-sitter-plum/queries/highlights.scm")).read())
        _TS = (Parser(lang), q, QueryCursor)
    return _TS


def ts_class(name):
    if name == "comment.unused":  # Helix: an unused binding such as `_`, not a comment
        return "plain"
    if name.startswith("comment"):
        return "comment"
    if name.startswith("string"):
        return "string"
    if name == "punctuation.special":
        return IGNORE
    if name.startswith(("number", "constant.numeric")):  # nvim/Zed names, Helix names
        return "number"
    if name.startswith("constant.character.escape"):
        return "string"
    if name.startswith(("keyword", "constant.builtin")) or name == "boolean":
        return "keyword"
    return "plain"


def treesitter_classes(data, ts=None):
    parser, query, QueryCursor = ts or ts_setup()
    tree = parser.parse(data)
    spans = []
    for pattern, caps in QueryCursor(query).matches(tree.root_node):
        for name, nodes in caps.items():
            if name.startswith("_") or name == "spell":
                continue
            for node in nodes:
                spans.append((node.start_byte, node.end_byte, pattern, name))
    # tree-sitter-highlight semantics: inner nodes override outer ones; for the same node the
    # first pattern wins. Apply outer first, and later patterns before earlier ones.
    spans.sort(key=lambda s: (-(s[1] - s[0]), -s[2]))
    cls = ["plain"] * len(data)
    for s, e, _, name in spans:
        c = ts_class(name)
        for i in range(s, e):
            cls[i] = c
    if tree.root_node.has_error:
        return cls, True
    return cls, False


# ---------------------------------------------------------------- TextMate

def tm_class(scopes):
    for sc in reversed(scopes.split()):
        if sc.startswith("comment") or sc.startswith("punctuation.definition.comment"):
            return "comment"
        if sc.startswith("punctuation.section.interpolation"):
            return IGNORE
        if sc.startswith(("storage.type.string", "constant.character.escape", "constant.other.format-spec", "meta.format-spec",
                          "punctuation.definition.string", "string")):
            return "string"
        if sc.startswith("meta.interpolation"):
            return "plain"
        if sc.startswith("constant.numeric"):
            return "number"
        if sc == "storage.type.plum":  # Sublime: a type name used in code (Sublime's convention)
            return "plain"
        if sc.startswith("keyword.operator.word"):
            return "keyword"
        if sc.startswith("keyword.operator"):
            return "plain"
        if sc.startswith(("keyword", "storage", "constant.language")):
            return "keyword"
        if sc.startswith("invalid"):
            return "error"
    return "plain"


def spans_all(cmd, files, classify, stdin=True):
    """Run a span-printing backend over `files` and classify each span's scopes."""
    if stdin:
        r = subprocess.run(cmd, input="\n".join(files), capture_output=True, text=True, check=True)
    else:
        r = subprocess.run(cmd, capture_output=True, text=True, check=True)
    out = {}
    for line in r.stdout.splitlines():
        if not line.startswith("{"):
            continue
        d = json.loads(line)
        size = os.path.getsize(d["file"])
        cls = ["plain"] * size
        for s, e, scopes in d["spans"]:
            c = classify(scopes)
            for i in range(s, min(e, size)):
                cls[i] = c
        out[d["file"]] = cls
    missing = [f for f in files if f not in out]
    if missing:
        raise RuntimeError(f"backend produced no output for {len(missing)} files: {r.stderr[-300:]}")
    return out


def textmate_all(files, grammar):
    return spans_all(["node", os.path.join(HERE, "tm.cjs"), grammar], files, tm_class)


# ---------------------------------------------------------------- highlight.js

def hljs_class(scopes):
    for sc in reversed(scopes.split()):
        if sc.startswith(("comment", "doctag")):
            return "comment"
        if sc == "subst":
            return "plain"
        if sc.startswith(("string", "char.escape", "regexp")):
            return "string"
        if sc == "number":
            return "number"
        if sc == "symbol":  # the grammar's format specs (`:>8`), like TextMate's format-spec scope
            return "string"
        if sc in ("keyword", "literal"):
            return "keyword"
    return "plain"


def hljs_all(files, language):
    return spans_all(["node", os.path.join(HERE, "hljs.mjs"), language], files, hljs_class)


# ---------------------------------------------------------------- Emacs

def emacs_class(faces):
    fs = faces.split()
    # faces are listed innermost (highest priority) first by font-lock
    for f in fs:
        if f in ("font-lock-comment-face", "font-lock-comment-delimiter-face", "font-lock-doc-face"):
            return "comment"
        if f == "font-lock-preprocessor-face":
            return IGNORE
        if f in ("font-lock-string-face", "font-lock-escape-face"):
            return "string"
        if f == "font-lock-number-face":
            return "number"
        if f == "font-lock-keyword-face":
            return "keyword"
        if f == "font-lock-constant-face":
            return "constant"
    return "plain"


def emacs_all(files, mode_el):
    import tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as t:
        t.write("\n".join(files))
    try:
        return spans_all(["emacs", "--batch", "-Q", "-l", mode_el, "-l", os.path.join(HERE, "emacs_hl.el"),
                          t.name], files, emacs_class, stdin=False)
    finally:
        os.unlink(t.name)


def agrees(rc, alt, g):
    """Does highlighter class `g` agree with reference class `rc` (or its policy alternative)?

    `constant` (Emacs' constant face, used for true/false/none, constants and module paths) agrees
    with keyword, plain or string: the face says "a value", not a lexical class."""
    if g == rc or g == alt:
        return True
    return g == "constant" and (rc in ("keyword", "plain") or alt == "string")


# ---------------------------------------------------------------- compare

def main():
    files = corpus()
    print(f"corpus: {len(files)} unique files", file=sys.stderr)
    tm = textmate_all(files, os.path.join(ORG, "branding/vscode/syntaxes/plum.tmLanguage.json"))
    backends = ["textmate", "treesitter", "pygments"]
    stats = {b: {"bytes": 0, "diff_bytes": 0, "raw_diff_bytes": 0, "confusion": collections.Counter(),
                 "tokens": collections.Counter(), "examples": collections.defaultdict(list),
                 "files_with_diff": 0} for b in backends}
    total = {"files": 0, "lex_errors": 0, "bytes": 0, "lines": 0, "ts_parse_errors": 0}
    for path in files:
        data = open(path, "rb").read()
        ref, kinds, alt = ref_classes(path, data)
        if ref is None:
            total["lex_errors"] += 1
            continue
        total["files"] += 1
        total["lines"] += data.count(b"\n")
        ts, ts_err = treesitter_classes(data)
        total["ts_parse_errors"] += ts_err
        got = {"textmate": tm[path], "treesitter": ts, "pygments": pygments_classes(data)}
        rel = os.path.relpath(path, ORG)
        for b in backends:
            st, g = stats[b], got[b]
            seen_tokens, any_diff = set(), False
            for i, rc in enumerate(ref):
                if rc is IGNORE or g[i] is IGNORE:
                    continue
                st["bytes"] += 1
                if rc != g[i]:
                    st["raw_diff_bytes"] += 1
                if not agrees(rc, alt[i], g[i]):
                    st["diff_bytes"] += 1
                    any_diff = True
                    kind, off = kinds[i]
                    key = (kind, rc, g[i])
                    if (off, key) not in seen_tokens:
                        seen_tokens.add((off, key))
                        st["confusion"][(rc, g[i])] += 1
                        st["tokens"][key] += 1
                        if len(st["examples"][key]) < 3:
                            line_no = data.count(b"\n", 0, off) + 1
                            ls = data.rfind(b"\n", 0, off) + 1
                            le = data.find(b"\n", off)
                            snippet = data[ls:le if le >= 0 else len(data)].decode("utf-8", "replace").strip()
                            st["examples"][key].append(f"{rel}:{line_no}: {snippet[:100]}")
            st["files_with_diff"] += any_diff
        total["bytes"] += sum(1 for c in ref if c is not IGNORE)
    os.makedirs(OUT, exist_ok=True)
    summary = {"corpus": total, "backends": {}}
    lines = ["# Spike report", "",
             f"Corpus: {total['files']} files, {total['lines']} lines, {total['bytes']} classified bytes "
             f"({total['lex_errors']} files with lexer errors skipped; tree-sitter parse errors in "
             f"{total['ts_parse_errors']}).", ""]
    for b in backends:
        st = stats[b]
        summary["backends"][b] = {
            "compared_bytes": st["bytes"], "diff_bytes": st["diff_bytes"],
            "agreement": round(1 - st["diff_bytes"] / max(st["bytes"], 1), 5),
            "raw_agreement": round(1 - st["raw_diff_bytes"] / max(st["bytes"], 1), 5),
            "files_with_diff": st["files_with_diff"],
            "diff_tokens": sum(st["tokens"].values()),
            "confusion": {f"{r}->{g}": n for (r, g), n in st["confusion"].most_common()},
            "patterns": [{"ref_kind": k, "ref": r, "got": g, "tokens": n, "examples": st["examples"][(k, r, g)]}
                         for (k, r, g), n in st["tokens"].most_common()],
        }
        s = summary["backends"][b]
        lines += [f"## {b}", "",
                  f"Agreement {s['agreement']:.2%} with the style policy ({s['raw_agreement']:.2%} raw) of {s['compared_bytes']} bytes; {s['diff_tokens']} "
                  f"disagreeing tokens in {s['files_with_diff']} files.", "",
                  "| reference token | ref | got | tokens | example |", "|---|---|---|---|---|"]
        for p in s["patterns"][:25]:
            ex = p["examples"][0].replace("|", "\\|") if p["examples"] else ""
            lines.append(f"| {p['ref_kind']} | {p['ref']} | {p['got']} | {p['tokens']} | `{ex}` |")
        lines.append("")
    json.dump(summary, open(os.path.join(OUT, "summary.json"), "w"), indent=1)
    open(os.path.join(OUT, "report.md"), "w").write("\n".join(lines))
    print("\n".join(lines[:4]), file=sys.stderr)
    for b in backends:
        s = summary["backends"][b]
        print(f"{b}: agreement {s['agreement']:.2%} (raw {s['raw_agreement']:.2%}), {s['diff_tokens']} tokens, {s['files_with_diff']} files",
              file=sys.stderr)


if __name__ == "__main__":
    main()


# ---------------------------------------------------------------- Sublime (syntect)

SUBLIME_BIN = os.path.join(HERE, "sublime-hl", "target", "release", "sublime-hl")


def sublime_all(files, syntax):
    return spans_all([SUBLIME_BIN, syntax], files, tm_class)
