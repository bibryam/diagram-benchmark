#!/usr/bin/env python3
"""Diagram Benchmark CLI. Plain files only, Python standard library only.

Run `python3 scripts/bench.py --help`. MIT licensed (see LICENSE.md).
"""
import argparse, datetime, hashlib, importlib.util, json, os, re, shutil, subprocess, sys, urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIGS = ("native", "agent", "agent+skill")
GROUP_ORDER = {"mcp": 0, "cli": 1, "manual": 2, "cannot": 3}
GROUP_TEXT = {"mcp": "drawing MCP (as researched)", "cli": "CLI, API or skill", "manual": "manual import",
              "cannot": "cannot do this task"}
CRITERIA = ("correctness", "clarity", "editability")
BLOCKS = {"prompt": "README.md", "gallery": "README.md", "tools": "README.md"}
RUN_FIELDS = ("run_id", "tool", "edition", "date", "configuration", "workflow", "model", "harness", "skill", "prompt",
              "status", "elapsed_seconds", "cost", "artifacts", "reproduction", "provenance", "reuse_terms")
# Must be present and not blank in every run. The word "unknown" is allowed; an empty value is not.
META_FIELDS = ("tool_version", "harness", "harness_version", "model", "integration_route", "settings")
META_LABELS = {"tool_version": "Tool version", "harness": "Harness", "harness_version": "Harness version",
               "model": "Model", "integration_route": "Route", "settings": "Settings"}


def missing_meta(r):
    return [k for k in META_FIELDS if not isinstance(r.get(k), str) or not r[k].strip()]


def die(msg):
    print("error: " + msg, file=sys.stderr)
    sys.exit(1)


# ---------- data access ----------
def read_json(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def write_json(p, d):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def prompt_info():
    h = sha(ROOT / "PROMPT.md")
    for f in sorted((ROOT / "prompts").glob("*.md")):
        if f.name != "README.md" and sha(f) == h:
            return {"version": f.stem, "sha256": h}
    die("PROMPT.md matches no snapshot in prompts/. Copy it to prompts/<version>.md first.")


def tools():
    return read_json(ROOT / "tools.json")


def find_tool(slug):
    for t in tools():
        if t["slug"] == slug:
            return t
    die("unknown tool '%s'. Run: python3 scripts/bench.py list" % slug)


def all_runs():
    runs = []
    for f in sorted((ROOT / "results").glob("*/*/run.json")):
        r = read_json(f)
        r["_dir"] = f.parent
        r["_reviews"] = [read_json(x) for x in sorted((f.parent / "reviews").glob("*.json"))]
        runs.append(r)
    return runs


def ok(run):
    return run["status"]["generation"] == "success" and run["status"]["export"] == "success"


def skill_key(skill):
    return None if not skill else (skill["name"], skill.get("revision"))


def tool_status(t, runs):
    mine = [r for r in runs if r["tool"] == t["slug"]]
    if any(ok(r) for r in mine):
        return "tested"
    if t["status"] == "blocked" or any(r["status"]["generation"] == "blocked" for r in mine):
        return "blocked"
    return "verified" if t["status"] == "verified" else "listed"


def rel(p, base=None):
    return Path(os.path.relpath(p, base or ROOT)).as_posix()


# ---------- commands: list / add-tool ----------
def cmd_list(a):
    runs = all_runs()
    print("%-26s %-9s %-7s %s" % ("slug", "status", "group", "name"))
    for t in tools():
        print("%-26s %-9s %-7s %s" % (t["slug"], tool_status(t, runs), t["group"], t["name"]))


def cmd_add_tool(a):
    ts = tools()
    arg = a.name_or_url.strip()
    if re.match(r"https?://", arg):
        host = urllib.parse.urlparse(arg).netloc.lower().removeprefix("www.")
        name, url = host.split(".")[0].capitalize(), arg
    else:
        name, url = arg, "unknown"
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    if any(t["slug"] == slug or t["name"].lower() == name.lower() for t in ts):
        die("tool '%s' is already in tools.json" % slug)
    ts.append({"slug": slug, "name": name, "official_url": url, "status": "listed", "edition": "unknown",
               "integration_route": "unknown", "documentation_url": "unknown", "can_create_and_export": "unknown",
               "prerequisites": "unknown", "group": "manual", "local": "unknown"})
    ts.sort(key=lambda t: t["name"].lower())
    write_json(ROOT / "tools.json", ts)
    print("added %s (status listed). Edit tools.json to fill in the unknown fields, then run build." % slug)


# ---------- runs ----------
def new_run_id(slug, config):
    day = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d")
    base = ROOT / "results" / slug
    n = 1
    while (base / ("%s-%s-%02d" % (config.replace("+", "-plus-"), day, n))).exists():
        n += 1
    return "%s-%s-%02d" % (config.replace("+", "-plus-"), day, n)


def skill_from(a):
    if a.config != "agent+skill":
        if a.skill:
            die("--skill is only valid with --config agent+skill")
        return None
    if not (a.skill and a.skill_source and a.skill_revision):
        die("agent+skill needs --skill, --skill-source and --skill-revision")
    return {"name": a.skill, "source": a.skill_source, "revision": a.skill_revision}


def existing_success(slug, config, skill, ph):
    for r in all_runs():
        if (r["tool"] == slug and r["configuration"] == config and r["prompt"]["sha256"] == ph
                and skill_key(r.get("skill")) == skill_key(skill) and ok(r)):
            return r
    return None


def load_adapter(slug):
    p = ROOT / "tools" / slug / "adapter.py"
    if not p.exists():
        return None
    spec = importlib.util.spec_from_file_location("adapter_" + slug.replace("-", "_"), p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def strip_fences(text):
    m = re.search(r"```[a-zA-Z0-9]*\n(.*?)```", text, re.S)
    return (m.group(1) if m else text).strip() + "\n"


def do_run(slug, a):
    t = find_tool(slug)
    ad = load_adapter(slug)
    if not ad:
        die("no adapter for %s (tools/%s/adapter.py). Use `import` for a manual result." % (slug, slug))
    pi = prompt_info()
    skill = skill_from(a)
    prev = existing_success(slug, a.config, skill, pi["sha256"])
    if prev and not a.repeat:
        print("skip %s: successful %s run %s already exists (use --repeat for a new run)" % (slug, a.config, prev["run_id"]))
        return 0
    # retry export from an existing drawing before generating another
    if not a.repeat:
        for r in reversed(all_runs()):
            st = r["status"]
            if (r["tool"] == slug and r["configuration"] == a.config and skill_key(r.get("skill")) == skill_key(skill)
                    and r["prompt"]["sha256"] == pi["sha256"] and st["generation"] == "success" and st["export"] == "failed"):
                print("retrying export for %s (drawing already exists)" % r["run_id"])
                res = ad.export(r["_dir"])
                r["status"]["export"], r["status"]["detail"] = res["export"], res["detail"]
                r["artifacts"].update(res.get("artifacts", {}))
                for k in ("_dir", "_reviews"):
                    r.pop(k)
                write_json(ROOT / "results" / slug / r["run_id"] / "run.json", r)
                return 0 if res["export"] == "success" else 1
    source = a.source
    if not source and a.host_cmd:
        out = subprocess.run(a.host_cmd, shell=True, input=(ROOT / "PROMPT.md").read_text(), capture_output=True, text=True)
        if out.returncode:
            print("host command failed: " + out.stderr[-300:])
            return 1
        tmp = ROOT / "results" / ".host-output.tmp"
        tmp.parent.mkdir(exist_ok=True)
        tmp.write_text(strip_fences(out.stdout))
        source = str(tmp)
    if not source:
        print("%s needs a host: pass --source FILE (written by your agent) or --host-cmd 'CMD' (prompt on stdin)" % slug)
        return 2
    rid = new_run_id(slug, a.config)
    rd = ROOT / "results" / slug / rid
    rd.mkdir(parents=True)
    started = datetime.datetime.now(datetime.timezone.utc)
    try:
        res = ad.generate(rd, Path(source))
    except Exception as e:  # failures are recorded, never hidden
        res = {"generation": "failed", "export": "not-attempted", "detail": "%s: %s" % (type(e).__name__, e),
               "artifacts": {}}
    run = {"schema": 1, "run_id": rid, "tool": slug, "edition": a.edition or t["edition"],
           "date": started.isoformat(timespec="seconds"), "configuration": a.config,
           "workflow": a.workflow or res.get("workflow", "unknown"), "model": a.model or "unknown",
           "harness": a.harness or "unknown", "harness_version": a.harness_version or "unknown",
           "tool_version": a.tool_version or res.get("tool_version") or "unknown",
           "integration_route": a.route or res.get("integration_route") or t["integration_route"],
           "settings": a.settings or res.get("settings") or "unknown", "skill": skill, "prompt": pi,
           "status": {"generation": res["generation"], "export": res["export"], "detail": res.get("detail", "")},
           "elapsed_seconds": None, "cost": None, "artifacts": res.get("artifacts", {}),
           "reproduction": res.get("reproduction", ""), "provenance": res.get("provenance", ""),
           "reuse_terms": res.get("reuse_terms", "unknown"), "imported": False, "notes": a.notes or ""}
    write_json(rd / "run.json", run)
    print("%s: generation=%s export=%s -> %s" % (rid, res["generation"], res["export"], rel(rd)))
    return 0 if res["export"] == "success" else 1


def cmd_run(a):
    sys.exit(do_run(a.tool, a))


def cmd_process(a):
    runs = all_runs()
    ts = [t for t in tools() if (not a.tools or t["slug"] in a.tools)]
    if not a.tools:  # eligible: researched as local, drawing-capable, with an adapter
        ts = [t for t in ts if t["group"] in ("mcp", "cli") and t["local"] is True and load_adapter(t["slug"])
              and tool_status(t, runs) != "tested"]
    ts.sort(key=lambda t: (GROUP_ORDER[t["group"]], t["name"].lower()))
    if a.limit:
        ts = ts[: a.limit]
    if not ts:
        print("nothing eligible")
    for t in ts:
        print("== " + t["slug"])
        do_run(t["slug"], a)


def cmd_import(a):
    t = find_tool(a.tool)
    pi = prompt_info()
    skill = skill_from(a)
    rid = new_run_id(a.tool, a.config)
    rd = ROOT / "results" / a.tool / rid
    arts = {}
    for key, files in (("source", [a.source] if a.source else []), ("export", a.export or []),
                       ("preview", [a.preview] if a.preview else [])):
        for f in files:
            if not Path(f).is_file():
                die("file not found: " + f)
    if not (a.export or a.preview):
        die("import needs at least --export or --preview (a real output)")
    rd.mkdir(parents=True)
    if a.source:
        arts["source"] = "source" + Path(a.source).suffix
        shutil.copy(a.source, rd / arts["source"])
    arts["export"] = []
    for i, f in enumerate(a.export or []):
        name = "export%s%s" % ("" if i == 0 else "-%d" % (i + 1), Path(f).suffix)
        shutil.copy(f, rd / name)
        arts["export"].append(name)
    pv = a.preview or (a.export[0] if a.export and Path(a.export[0]).suffix.lower() in (".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg") else None)
    if pv:
        arts["preview"] = arts["export"][0] if not a.preview else "preview" + Path(pv).suffix
        if a.preview:
            shutil.copy(pv, rd / arts["preview"])
    run = {"schema": 1, "run_id": rid, "tool": a.tool, "edition": a.edition, "date": a.date or datetime.date.today().isoformat(),
           "configuration": a.config, "workflow": a.workflow, "model": a.model or "unknown", "harness": a.harness or "unknown",
           "harness_version": a.harness_version or "unknown", "tool_version": a.tool_version or "unknown",
           "integration_route": a.route or "unknown", "settings": a.settings or "unknown",
           "skill": skill, "prompt": pi,
           "status": {"generation": "success", "export": "success", "detail": "manual import"},
           "elapsed_seconds": None, "cost": None, "artifacts": arts, "reproduction": a.reproduction or "unknown",
           "provenance": a.provenance, "reuse_terms": a.reuse_terms or "unknown", "imported": True, "notes": a.notes or ""}
    write_json(rd / "run.json", run)
    print("imported %s. Now run: python3 scripts/bench.py build" % rel(rd))


# ---------- reviews ----------
def validate_review(r):
    errs = []
    if not str(r.get("reviewer", "")).strip():
        errs.append("reviewer is missing")
    scores = r.get("scores")
    if not isinstance(scores, dict) or not scores:
        errs.append("scores must assess at least one dimension")
        return errs
    for k, v in scores.items():
        if k not in CRITERIA:
            errs.append("unknown dimension '%s'" % k)
        elif isinstance(v, bool) or not isinstance(v, int) or not 1 <= v <= 5:
            errs.append("%s must be an integer 1-5, got %r" % (k, v))
        if not str((r.get("rationale") or {}).get(k, "")).strip():
            errs.append("%s needs a short rationale" % k)
    return errs


def cmd_review(a):
    rd = ROOT / "results" / a.tool / a.run_id
    if not (rd / "run.json").exists():
        die("no such run: %s/%s" % (a.tool, a.run_id))
    rv = {"reviewer": a.reviewer, "date": datetime.date.today().isoformat(), "scores": {}, "rationale": {}}
    for c in CRITERIA:
        v, why = getattr(a, c), getattr(a, c + "_why")
        if v is not None:
            rv["scores"][c], rv["rationale"][c] = v, why or ""
    errs = validate_review(rv)
    if errs:
        die("; ".join(errs))
    handle = re.sub(r"[^a-z0-9_-]+", "-", a.reviewer.lower()).strip("-")
    n, f = 1, None
    while True:
        f = rd / "reviews" / ("%s-%s%s.json" % (handle, rv["date"], "" if n == 1 else "-%d" % n))
        if not f.exists():
            break
        n += 1
    write_json(f, rv)
    print("wrote " + rel(f))


# ---------- gallery / index ----------
def run_links(r):
    base = r["_dir"]
    return {k: (base / v) for k, v in r["artifacts"].items() if isinstance(v, str)}


def score_text(r):
    lines = []
    for rv in r["_reviews"]:
        parts = ["%s %s" % (c.capitalize(), rv["scores"].get(c, "not assessed")) for c in CRITERIA]
        lines.append("@%s: %s" % (rv["reviewer"].lstrip("@"), ", ".join(parts)))
    return lines


def gallery_md():
    runs = all_runs()
    good = [r for r in runs if ok(r) and r["artifacts"].get("preview")]
    if not good:
        return "No real diagram has been exported yet. Nothing is shown here until a tool produces one.\n"
    out = []
    for r in runs:  # runs without an export are listed in text only; their previews are not tool output
        if not ok(r) and r["status"]["generation"] == "success":
            sk = r.get("skill")
            skt = " (%s, skill: %s %s from %s)" % (r["configuration"], sk["name"], sk.get("revision"), sk.get("source")) if isinstance(sk, dict) else ""
            out.append("Not shown (no export from the tool): [%s %s](%s)%s. %s\n" % (r["tool"], r["run_id"], rel(r["_dir"]) + "/", skt, r["status"].get("detail", "")))
    for t in tools():
        mine = [r for r in good if r["tool"] == t["slug"]]
        if not mine:
            continue
        out.append("### %s\n" % t["name"])
        feats = []
        for cfg in CONFIGS:
            c = sorted([r for r in mine if r["configuration"] == cfg], key=lambda r: (r["date"], r["run_id"]))
            by_skill = {}
            for r in c:
                by_skill.setdefault(skill_key(r.get("skill")), r)  # first completed run per configuration
            feats += list(by_skill.values())
        cells, caps = [], []
        for r in feats:
            prev = rel(r["_dir"] / r["artifacts"]["preview"])
            folder = rel(r["_dir"]) + "/"
            cells.append('<a href="%s"><img src="%s" width="700" alt="%s, %s run"></a>' % (folder, prev, t["name"], r["configuration"]))
            cap = "**%s**%s<br>Run: [%s](%s) (details, source, logs)<br>Workflow: %s" % (
                r["configuration"], " (skill: %s %s)" % (r["skill"]["name"], r["skill"]["revision"]) if r.get("skill") else "",
                r["run_id"], folder, r["workflow"])
            for k in META_FIELDS:
                cap += "<br>%s: %s" % (META_LABELS[k], r.get(k, "MISSING"))
            if r["status"].get("detail"):
                cap += "<br>Note: " + r["status"]["detail"]
            cap = cap.replace("|", "/")
            sc = score_text(r)
            if sc:
                cap += "<br>Human scores: " + "; ".join(sc)
            caps.append(cap)
        out.append("| " + " | ".join(["&nbsp;"] * len(cells)) + " |")
        out.append("|" + "---|" * len(cells))
        out.append("| " + " | ".join(cells) + " |")
        out.append("| " + " | ".join(caps) + " |")
        out.append("")
        allr = sorted([r for r in runs if r["tool"] == t["slug"]], key=lambda r: (r["date"], r["run_id"]))
        out.append("All attempts: " + ", ".join("[%s](%s) (%s)" % (r["run_id"], rel(r["_dir"] / "run.json"),
                   "ok" if ok(r) else "generation " + r["status"]["generation"] + ", export " + r["status"]["export"]) for r in allr) + "\n")
    return "\n".join(out)


def tools_md():
    runs = all_runs()
    out = ["| Tool | Status | Edition and route |", "|---|---|---|"]
    for t in tools():
        st = tool_status(t, runs)
        if t.get("reason_not_runnable"):
            note = "Not runnable for this task: " + t["reason_not_runnable"]
        elif st in ("verified", "tested"):
            note = "%s. Route: %s" % (t["edition"], t["integration_route"])
        else:
            note = GROUP_TEXT[t["group"]] + ("; hosted account needed" if t["prerequisites"].startswith("hosted account") else "")
            if t.get("owner_action"):
                note += "; needs a sign-in or key, see [owner steps](tools/OWNER-KEYS.md)"
        link = "[%s](%s)" % (t["name"], t["official_url"]) if t["official_url"].startswith("http") else t["name"]
        out.append("| %s | %s | %s |" % (link, st, note.replace("|", "/")))
    return "\n".join(out) + "\n"


def prompt_md():
    pi = prompt_info()
    body = (ROOT / "PROMPT.md").read_text(encoding="utf-8")
    return "Prompt version `%s`, SHA-256 `%s`. Canonical file: [PROMPT.md](PROMPT.md).\n\n````text\n%s````\n" % (pi["version"], pi["sha256"], body)


def index_md():
    runs = all_runs()
    out = ["# Results index", "", "Generated by `python3 scripts/bench.py build`. Do not edit by hand.", ""]
    if not runs:
        return "\n".join(out + ["No runs recorded yet.", ""])
    out += ["| Tool | Run | Configuration | Tool version | Harness | Harness version | Model | Route | Settings | Generation | Export | Prompt | Reviews | Files |",
            "|" + "---|" * 14]
    for r in sorted(runs, key=lambda r: (r["tool"], r["date"], r["run_id"])):
        files = []
        for k, v in r["artifacts"].items():
            for x in (v if isinstance(v, list) else [v]):
                link = "[%s](%s)" % (x, rel(r["_dir"] / x, ROOT / "results"))
                if link not in files:
                    files.append(link)
        meta = [r.get(k, "MISSING").replace("|", "/") for k in META_FIELDS]
        out.append(("| %s | [%s](%s)" + " | %s" * 9 + " | %s %s | %d | %s |") % (
            r["tool"], r["run_id"], rel(r["_dir"] / "run.json", ROOT / "results"), r["configuration"],
            meta[0], meta[1], meta[2], meta[3], meta[4], meta[5],
            r["status"]["generation"], r["status"]["export"], r["prompt"]["version"], r["prompt"]["sha256"][:8],
            len(r["_reviews"]), ", ".join(files)))
    return "\n".join(out) + "\n"


def replace_block(text, name, body):
    pat = re.compile(r"(<!-- %s:start -->\n).*?(<!-- %s:end -->)" % (name, name), re.S)
    if not pat.search(text):
        die("README.md is missing markers <!-- %s:start --> / <!-- %s:end -->" % (name, name))
    return pat.sub(lambda m: m.group(1) + body + m.group(2), text)


def rendered():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    for n, f in (("prompt", prompt_md), ("gallery", gallery_md), ("tools", tools_md)):
        text = replace_block(text, n, f())
    return text, index_md()


def cmd_build(a):
    text, idx = rendered()  # offline; never runs a tool
    (ROOT / "README.md").write_text(text, encoding="utf-8")
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results" / "README.md").write_text(idx, encoding="utf-8")
    print("built README.md and results/README.md")


# ---------- check ----------
def cmd_check(a):
    errs = []
    pi = prompt_info()
    snap = [f for f in (ROOT / "prompts").glob("*.md") if f.name != "README.md"]
    for f in snap:
        if not f.read_text().endswith("\n") or f.read_text().endswith("\n\n"):
            errs.append("%s must end with exactly one newline" % rel(f))
    ts = tools()
    names = [t["name"].lower() for t in ts]
    if names != sorted(names):
        errs.append("tools.json is not alphabetical")
    if len({t["slug"] for t in ts}) != len(ts):
        errs.append("tools.json has duplicate slugs")
    for t in ts:
        for k in ("slug", "name", "official_url", "status", "edition", "integration_route", "documentation_url",
                  "can_create_and_export", "prerequisites", "group"):
            if k not in t:
                errs.append("tool %s lacks %s" % (t.get("slug"), k))
    known = {t["slug"] for t in ts}
    hashes = {sha(f) for f in snap}
    runs = all_runs()
    for r in runs:
        where = rel(r["_dir"] / "run.json")
        for k in RUN_FIELDS:
            if k not in r:
                errs.append("%s lacks %s" % (where, k))
        for k in missing_meta(r):
            errs.append("%s: %s is missing or blank (write unknown if it is not known)" % (where, k))
        if r.get("tool") not in known:
            errs.append("%s names unknown tool" % where)
        if r["configuration"] not in CONFIGS:
            errs.append("%s has bad configuration" % where)
        if (r["configuration"] == "agent+skill") != bool(r.get("skill")):
            errs.append("%s: skill must be set exactly for agent+skill" % where)
        elif r.get("skill") and not (isinstance(r["skill"], dict) and all(
                str(r["skill"].get(k, "")).strip() for k in ("name", "source", "revision"))):
            errs.append("%s: skill needs name, source and revision" % where)
        if r["prompt"]["sha256"] not in hashes:
            errs.append("%s: prompt hash matches no snapshot in prompts/" % where)
        for v in r["artifacts"].values():
            for x in (v if isinstance(v, list) else [v]):
                if not (r["_dir"] / x).is_file():
                    errs.append("%s: missing artifact %s" % (where, x))
        if ok(r) and not r["artifacts"].get("export"):
            errs.append("%s: successful run has no export" % where)
        for f in sorted((r["_dir"] / "reviews").glob("*.json")):
            for e in validate_review(read_json(f)):
                errs.append("%s: %s" % (rel(f), e))
    git = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--", ".env.local", ".env"], capture_output=True, text=True)
    for tracked in git.stdout.split():
        errs.append("%s is tracked by git. It holds secrets: run `git rm --cached %s` and rotate the key" % (tracked, tracked))
    text, idx = rendered()
    if (ROOT / "README.md").read_text(encoding="utf-8") != text:
        errs.append("README.md is out of date (prompt copy, gallery or tools table). Run: python3 scripts/bench.py build")
    p = ROOT / "results" / "README.md"
    if not p.exists() or p.read_text(encoding="utf-8") != idx:
        errs.append("results/README.md is out of date. Run: python3 scripts/bench.py build")
    for m in re.finditer(r'(?:\]\(|src=")((?!https?:)[^)"#]+)', text):
        if not (ROOT / m.group(1)).exists():
            errs.append("README.md links to missing file " + m.group(1))
    for e in errs:
        print("FAIL: " + e)
    print("check: %d problem(s); prompt %s %s; %d run(s)" % (len(errs), pi["version"], pi["sha256"][:12], len(runs)))
    sys.exit(1 if errs else 0)


def main():
    global ROOT
    ap = argparse.ArgumentParser(prog="bench.py", description="Diagram Benchmark CLI")
    ap.add_argument("--root", help="repository root (default: this checkout); used by tests")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list", help="list tools and statuses").set_defaults(f=cmd_list)
    p = sub.add_parser("add-tool", help="register a tool by name or official URL")
    p.add_argument("name_or_url")
    p.set_defaults(f=cmd_add_tool)

    def runopts(p):
        p.add_argument("--config", choices=CONFIGS, default="agent")
        p.add_argument("--skill"), p.add_argument("--skill-source"), p.add_argument("--skill-revision")
        p.add_argument("--source", help="drawing source written by the host agent")
        p.add_argument("--host-cmd", help="shell command: prompt on stdin, tool input on stdout")
        p.add_argument("--model"), p.add_argument("--harness"), p.add_argument("--workflow"), p.add_argument("--edition")
        p.add_argument("--harness-version"), p.add_argument("--tool-version"), p.add_argument("--route"), p.add_argument("--settings")
        p.add_argument("--notes")
        p.add_argument("--repeat", action="store_true", help="make a new run even if one succeeded")
    p = sub.add_parser("run", help="run one tool")
    p.add_argument("tool")
    runopts(p)
    p.set_defaults(f=cmd_run)
    p = sub.add_parser("process", help="run eligible tools (or the listed ones) one after another")
    p.add_argument("tools", nargs="*")
    p.add_argument("--limit", type=int)
    runopts(p)
    p.set_defaults(f=cmd_process)
    p = sub.add_parser("import", help="import a manual result with provenance")
    p.add_argument("tool")
    p.add_argument("--config", choices=CONFIGS, required=True)
    p.add_argument("--skill"), p.add_argument("--skill-source"), p.add_argument("--skill-revision")
    p.add_argument("--edition", required=True), p.add_argument("--workflow", required=True)
    p.add_argument("--provenance", required=True, help="who made it, when, how")
    p.add_argument("--export", action="append"), p.add_argument("--preview"), p.add_argument("--source")
    p.add_argument("--model"), p.add_argument("--harness"), p.add_argument("--date")
    p.add_argument("--harness-version"), p.add_argument("--tool-version"), p.add_argument("--route"), p.add_argument("--settings")
    p.add_argument("--reproduction"), p.add_argument("--reuse-terms"), p.add_argument("--notes")
    p.set_defaults(f=cmd_import)
    p = sub.add_parser("review", help="add a human review to a run")
    p.add_argument("tool"), p.add_argument("run_id"), p.add_argument("--reviewer", required=True)
    for c in CRITERIA:
        p.add_argument("--" + c, type=int), p.add_argument("--%s-why" % c)
    p.set_defaults(f=cmd_review)
    sub.add_parser("build", help="rebuild README blocks and results/README.md (offline)").set_defaults(f=cmd_build)
    sub.add_parser("check", help="check prompt sync, metadata, paths, reviews, links").set_defaults(f=cmd_check)
    a = ap.parse_args()
    if a.root:
        ROOT = Path(a.root).resolve()
    a.f(a)


if __name__ == "__main__":
    main()
