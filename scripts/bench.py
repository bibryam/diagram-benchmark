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


def prompt_info(version=None):
    """The prompt a run uses: PROMPT.md (current version) by default, else prompts/<version>.md."""
    if version:
        f = ROOT / "prompts" / (version + ".md")
        if version == "README" or not re.fullmatch(r"[A-Za-z0-9._-]+", version) or not f.is_file():
            die("no prompt version '%s': expected prompts/%s.md" % (version, version))
        return {"version": version, "sha256": sha(f)}
    h = sha(ROOT / "PROMPT.md")
    for f in sorted((ROOT / "prompts").glob("*.md")):
        if f.name != "README.md" and sha(f) == h:
            return {"version": f.stem, "sha256": h}
    die("PROMPT.md matches no snapshot in prompts/. Copy it to prompts/<version>.md first.")


def prompt_text(pi):
    return (ROOT / "prompts" / (pi["version"] + ".md")).read_text(encoding="utf-8")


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


def short_id(v):
    """'Kiro (KiroCrew worker session)' -> 'kiro'; 'unknown (why)' -> 'unknown'. Used to match model and harness."""
    return (re.split(r"[(,]", v or "")[0].strip() or "unknown").lower()


def run_key(r):
    """What makes two runs the same test: prompt, configuration, skill, model, harness."""
    return (r["prompt"]["sha256"], r["configuration"], skill_key(r.get("skill")), short_id(r.get("model")),
            short_id(r.get("harness")))


def wanted_key(a, skill, pi):
    return (pi["sha256"], a.config, skill_key(skill), short_id(a.model), short_id(a.harness))


def existing_success(slug, key):
    for r in all_runs():
        if r["tool"] == slug and run_key(r) == key and ok(r):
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
    pi = prompt_info(a.prompt)
    skill = skill_from(a)
    key = wanted_key(a, skill, pi)
    prev = existing_success(slug, key)
    if prev and not a.repeat:
        print("skip %s: successful run %s already exists for prompt %s, %s, model %s, harness %s (use --repeat for a new run)"
              % (slug, prev["run_id"], pi["version"], a.config, key[3], key[4]))
        return 0
    # retry export from an existing drawing before generating another
    if not a.repeat:
        for r in reversed(all_runs()):
            st = r["status"]
            if (r["tool"] == slug and run_key(r) == key and st["generation"] == "success" and st["export"] == "failed"):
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
        out = subprocess.run(a.host_cmd, shell=True, input=prompt_text(pi), capture_output=True, text=True)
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
        key = wanted_key(a, skill_from(a), prompt_info(a.prompt))  # done = a success with this same key
        ts = [t for t in ts if t["group"] in ("mcp", "cli") and t["local"] is True and load_adapter(t["slug"])
              and not any(r["tool"] == t["slug"] and run_key(r) == key and ok(r) for r in runs)]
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
    pi = prompt_info(a.prompt)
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


ARTICLE = "https://generativeprogrammer.com/p/architecture-diagramming-tools-and"
GALLERY_WIDTH, PAGE_WIDTH = 720, 900
CONFIG_TEXT = {"native": "native", "agent": "agent", "agent+skill": "agent + skill"}
MIN_SIDE = 64  # a gallery image smaller than this on either side is treated as a test fixture


def by_date(rs):
    return sorted(rs, key=lambda r: (r["date"], r["run_id"]))


def featured(runs, slug):
    """First completed run with a picture, per configuration (and per skill for agent+skill)."""
    mine = by_date([r for r in runs if r["tool"] == slug and ok(r) and r["artifacts"].get("preview")])
    feats = []
    for cfg in CONFIGS:
        seen = set()
        for r in mine:
            if r["configuration"] == cfg and skill_key(r.get("skill")) not in seen:
                seen.add(skill_key(r.get("skill")))
                feats.append(r)
    return feats


def harness_short(h):
    h = re.split(r"[,(]", h or "")[0].strip()
    return "" if not h or h.lower().startswith("kiro") or h.lower() == "unknown" else h


def config_label(r):
    h = harness_short(r.get("harness"))
    return CONFIG_TEXT[r["configuration"]] + (", " + h if h else "")


def cell(v):  # one markdown table cell
    return str(v).replace("|", "/").replace("<", "&lt;").replace("\r", "").replace("\n", "<br>")


def png_size(p):
    b = Path(p).read_bytes()[:24]
    if b[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return int.from_bytes(b[16:20], "big"), int.from_bytes(b[20:24], "big")


def is_fixture(r):
    if any("fixture" in str(r.get(k, "")).lower() for k in ("edition", "workflow", "provenance")):
        return True
    sz = png_size(r["_dir"] / r["artifacts"]["preview"]) if r["artifacts"].get("preview") else None
    return bool(sz) and min(sz) < MIN_SIDE


def tool_page(slug):
    return ROOT / "results" / slug / "README.md"


def notes_link(t):
    """Where the top README sends a reader for a tool without a picture."""
    if (ROOT / "results" / t["slug"]).is_dir() and any((ROOT / "results" / t["slug"]).glob("*/run.json")):
        return "results/%s/README.md" % t["slug"]
    for f in ("NOTES.md", "README.md"):
        if (ROOT / "tools" / t["slug"] / f).is_file():
            return "tools/%s/%s" % (t["slug"], f)
    return t["official_url"] if t["official_url"].startswith("http") else None


def gallery_md(runs):
    """One entry per featured run, stacked vertically: tool name, configuration, links, picture."""
    out = []
    for t in tools():
        for r in featured(runs, t["slug"]):
            page = "results/%s/README.md" % t["slug"]
            img = rel(r["_dir"] / r["artifacts"]["preview"])
            links = ["[run details](%s)" % page]
            if (ROOT / "tools" / t["slug"] / "SETUP.md").is_file():
                links.append("[setup](tools/%s/SETUP.md)" % t["slug"])
            out += ["### %s" % t["name"], "",
                    "%s · %s" % (config_label(r), " · ".join(links)), "",
                    '<a href="%s"><img src="%s" width="%d" alt="%s, %s"></a>' % (
                        page, img, GALLERY_WIDTH, t["name"], config_label(r)), ""]
    if not out:
        return "No real diagram has been exported yet. Nothing is shown here until a tool produces one.\n"
    return "\n".join(out)


def all_tools_md(runs):
    """Every catalog tool, alphabetical, with what was tested and what was not."""
    out = ["| Tool | Status | Details |", "|---|---|---|"]
    for t in sorted(tools(), key=lambda t: t["name"].lower()):
        feats = featured(runs, t["slug"])
        mine = [r for r in runs if r["tool"] == t["slug"]]
        if feats:
            status = "✅ Tested: " + "; ".join(sorted({config_label(r) for r in feats}))
        elif tool_status(t, runs) == "blocked":
            status = "❌ Blocked"
        elif t.get("reason_not_runnable"):
            status = "❌ Cannot draw from a prompt"
        elif any(r["status"]["generation"] == "success" for r in mine):
            status = "⏳ To do: drawn, not exported"
        elif t.get("owner_action"):
            status = "⏳ To do: needs a sign-in or key"
        else:
            status = "⏳ To do"
        details = []
        if mine:
            details.append("[results](results/%s/README.md)" % t["slug"])
        if (ROOT / "tools" / t["slug"] / "SETUP.md").is_file():
            details.append("[setup](tools/%s/SETUP.md)" % t["slug"])
        elif notes_link(t) and not notes_link(t).startswith(("http", "results/")):
            details.append("[notes](%s)" % notes_link(t))
        name = "[%s](%s)" % (t["name"], t["official_url"]) if t["official_url"].startswith("http") else t["name"]
        out.append("| %s | %s | %s |" % (name, cell(status), " · ".join(details) or "-"))
    return "\n".join(out) + "\n"


def readme_md(runs):
    pi = prompt_info()
    return "\n".join([
        "# Diagram Benchmark", "",
        '<img src="assets/overview.png" alt="Diagram AI Benchmark: the same Kubernetes diagram drawn by 16 tools" width="100%">', "",
        "Testing the tools listed in [Architecture Diagramming Tools and AI Generators](%s), "
        "inspired by Simon Willison's [pelican-bicycle](https://github.com/simonw/pelican-bicycle)." % ARTICLE, "",
        "## Results", "",
        gallery_md(runs),
        "## All tools", "",
        "Every tool from the [source article](%s), alphabetical. ✅ tested · ⏳ to do · ❌ cannot be tested. The full run log is in [results/README.md](results/README.md)." % ARTICLE, "",
        all_tools_md(runs),
        "## The prompt", "",
        "Paste it into a fresh session, once, with no follow-ups. Generated from [PROMPT.md](PROMPT.md); "
        "`python3 scripts/bench.py check` fails if the two differ.", "",
        "<details>",
        "<summary><b>Show the prompt</b> (<code>%s</code>)</summary>" % pi["version"], "",
        prompt_md(),
        "</details>", "",
        "## Request a tool", "",
        "Open a pull request that adds the tool to [tools.json](tools.json) "
        "(`python3 scripts/bench.py add-tool \"https://tool.example\"`), with a link to how an agent can drive it. "
        "I run every tool myself, the same way, so results stay comparable. "
        "Rules, setup and the runner: [CONTRIBUTING.md](CONTRIBUTING.md). Scoring: [RUBRIC.md](RUBRIC.md).", "",
        "## License", "",
        "By Bilgin Ibryam. Text CC BY 4.0, code MIT, see [LICENSE.md](LICENSE.md). "
        "Credit line: \"Tested with Diagram Benchmark by Bilgin Ibryam.\"", ""])


def cost_text(c):
    if c is None:
        return "unknown"
    if isinstance(c, dict) and isinstance(c.get("usd"), (int, float)):
        return "$%.2f" % c["usd"] + (" (%s)" % c["basis"] if c.get("basis") else "")
    return json.dumps(c, ensure_ascii=False) if not isinstance(c, str) else c


def files_md(r, base):
    files = []
    for v in r["artifacts"].values():
        for x in (v if isinstance(v, list) else [v]):
            link = "[%s](%s)" % (x, rel(r["_dir"] / x, base))
            if link not in files:
                files.append(link)
    return ", ".join(files)


def tool_page_md(t, runs):
    base = ROOT / "results" / t["slug"]
    mine = by_date([r for r in runs if r["tool"] == t["slug"]])
    links = ["[All tools](../../README.md)"]
    if t["official_url"].startswith("http"):
        links.append("[Tool site](%s)" % t["official_url"])
    if (ROOT / "tools" / t["slug"] / "SETUP.md").is_file():
        links.append("Repeat or vary this test: [SETUP.md](../../tools/%s/SETUP.md)" % t["slug"])
    if (ROOT / "tools" / t["slug"]).is_dir():
        links.append("Setup notes: [tools/%s/](../../tools/%s/)" % (t["slug"], t["slug"]))
    links.append("[Rubric](../../RUBRIC.md)")
    out = ["# %s" % t["name"], "", "Generated by `python3 scripts/bench.py build`. Do not edit by hand.", "",
           " · ".join(links), ""]
    feats = featured(runs, t["slug"])
    if not feats:
        out += ["No exported picture yet. The attempts are listed below.", ""]
    for r in feats:
        folder = rel(r["_dir"], base) + "/"
        img = rel(r["_dir"] / r["artifacts"]["preview"], base)
        out += ["## %s" % config_label(r), "",
                '<a href="%s"><img src="%s" width="%d" alt="%s, %s"></a>' % (folder, img, PAGE_WIDTH, t["name"], config_label(r)), ""]
        facts = [("Run", "[%s](%s) ([run.json](%s))" % (r["run_id"], folder, rel(r["_dir"] / "run.json", base))),
                 ("Configuration", r["configuration"]), ("Date", r["date"]), ("Edition", r["edition"]),
                 ("Workflow", r["workflow"])]
        facts += [(META_LABELS[k], r.get(k, "MISSING")) for k in META_FIELDS]
        if r.get("skill"):
            sk = r["skill"]
            facts.append(("Skill", "%s %s from %s" % (sk["name"], sk.get("revision"), sk.get("source"))))
        facts += [("Export", r["status"].get("detail") or r["status"]["export"]), ("Provenance", r.get("provenance") or "unknown"),
                  ("Time", "%s s" % r["elapsed_seconds"] if r.get("elapsed_seconds") is not None else "unknown"),
                  ("Cost", cost_text(r.get("cost"))), ("Reuse terms", r.get("reuse_terms") or "unknown")]
        if r.get("notes"):
            facts.append(("Notes", r["notes"]))
        facts.append(("Human scores", "; ".join(score_text(r)) or "none yet"))
        facts.append(("Files", files_md(r, base)))
        out += ["| Fact | Value |", "|---|---|"] + ["| %s | %s |" % (k, v if k in ("Run", "Files") else cell(v)) for k, v in facts]
        out.append("")
    out += ["## All attempts", "", "| Run | Configuration | Generation | Export | Detail |", "|---|---|---|---|---|"]
    for r in mine:
        out.append("| [%s](%s) ([run.json](%s)) | %s | %s | %s | %s |" % (
            r["run_id"], rel(r["_dir"], base) + "/", rel(r["_dir"] / "run.json", base), config_label(r),
            r["status"]["generation"], r["status"]["export"], cell(r["status"].get("detail") or "")))
    return "\n".join(out) + "\n"


def tools_md(prefix=""):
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
                note += "; needs a sign-in or key, see [owner steps](%stools/OWNER-KEYS.md)" % prefix
        link = "[%s](%s)" % (t["name"], t["official_url"]) if t["official_url"].startswith("http") else t["name"]
        if any(r["tool"] == t["slug"] for r in runs):
            link += " ([results](%s/README.md))" % t["slug"]
        out.append("| %s | %s | %s |" % (link, st, note.replace("|", "/")))
    return "\n".join(out) + "\n"


def prompt_md():
    pi = prompt_info()
    body = (ROOT / "PROMPT.md").read_text(encoding="utf-8")
    return "Prompt version `%s`, SHA-256 `%s`. Canonical file: [PROMPT.md](PROMPT.md).\n\n````text\n%s````\n" % (pi["version"], pi["sha256"], body)


def index_md():
    runs = all_runs()
    out = ["# Results index", "", "Generated by `python3 scripts/bench.py build`. Do not edit by hand. "
           "Pictures are in the [gallery](../README.md); each tool with a run has its own page, linked below.", "",
           "## Tools", "",
           "The catalog has %d tools, matching the [source article](%s). Status: *listed* (in the catalog only), "
           "*verified* (integration checked against official docs and run), *tested* (a real result exists), "
           "*blocked* (a run was blocked, reason in the run record). Integration details for tools that are not "
           "verified come from research and have not been re-checked." % (len(tools()), ARTICLE), "",
           tools_md("../"), "## Runs", ""]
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
        out.append(("| [%s](%s/README.md) | [%s](%s)" + " | %s" * 9 + " | %s %s | %d | %s |") % (
            r["tool"], r["tool"], r["run_id"], rel(r["_dir"] / "run.json", ROOT / "results"), r["configuration"],
            meta[0], meta[1], meta[2], meta[3], meta[4], meta[5],
            r["status"]["generation"], r["status"]["export"], r["prompt"]["version"], r["prompt"]["sha256"][:8],
            len(r["_reviews"]), ", ".join(files)))
    return "\n".join(out) + "\n"


def rendered():
    """Every generated page: {path: text}. README.md is fully generated; there are no hand-edited parts."""
    runs = all_runs()
    pages = {ROOT / "README.md": readme_md(runs), ROOT / "results" / "README.md": index_md()}
    for t in tools():
        if any(r["tool"] == t["slug"] for r in runs):
            pages[tool_page(t["slug"])] = tool_page_md(t, runs)
    return pages


def cmd_build(a):
    pages = rendered()  # offline; never runs a tool
    for p, text in pages.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    print("built README.md, results/README.md and %d tool page(s)" % (len(pages) - 2))


def link_errors(path, text):
    errs = []
    for m in re.finditer(r'(?:\]\(|src="|href=")((?!https?:|mailto:|#)[^)"#]+)', text):
        if not (path.parent / urllib.parse.unquote(m.group(1))).exists():
            errs.append("%s links to missing file %s" % (rel(path), m.group(1)))
    return errs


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
        if t.get("status") not in ("listed", "verified", "tested", "blocked"):
            errs.append("tool %s has unknown status %r (use listed, verified, tested or blocked)" % (t.get("slug"), t.get("status")))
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
        else:
            pf = ROOT / "prompts" / (str(r["prompt"].get("version")) + ".md")
            if not pf.is_file() or sha(pf) != r["prompt"]["sha256"]:
                errs.append("%s: prompt version %s does not match its SHA-256" % (where, r["prompt"].get("version")))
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
    pages = rendered()
    readme = ROOT / "README.md"
    have = readme.read_text(encoding="utf-8") if readme.exists() else ""
    if prompt_md() not in have:
        errs.append("README.md prompt copy does not match PROMPT.md. Run: python3 scripts/bench.py build")
    for p, text in pages.items():
        if not p.exists() or p.read_text(encoding="utf-8") != text:
            errs.append("%s is out of date or missing. Run: python3 scripts/bench.py build" % rel(p))
    for p in [readme] + sorted((ROOT / "results").glob("*/README.md")):
        if p.exists():
            errs += link_errors(p, p.read_text(encoding="utf-8"))
    for t in ts:
        setup = ROOT / "tools" / t["slug"] / "SETUP.md"
        if any(r["tool"] == t["slug"] and ok(r) for r in runs) and not setup.is_file():
            errs.append("%s has a run but no %s (how to repeat it)" % (t["slug"], rel(setup)))
        if setup.is_file() and re.search(r"(?<![\w.])/(Users|home|tmp|private|var/folders)/", setup.read_text(encoding="utf-8")):
            errs.append("%s names an absolute local path; use a repo-relative path or a placeholder" % rel(setup))
        page = tool_page(t["slug"])
        text = page.read_text(encoding="utf-8") if page.exists() else ""
        for r in [r for r in runs if r["tool"] == t["slug"]]:
            if ok(r) and "(%s/run.json)" % r["run_id"] not in text:
                errs.append("%s does not list run %s" % (rel(page), r["run_id"]))
        for r in featured(runs, t["slug"]):
            img = rel(r["_dir"] / r["artifacts"]["preview"])
            if 'src="%s"' % rel(r["_dir"] / r["artifacts"]["preview"], page.parent) not in text:
                errs.append("%s does not show %s" % (rel(page), img))
            if 'src="%s"' % img not in have:
                errs.append("README.md gallery does not show %s" % img)
            if is_fixture(r):
                errs.append("README.md gallery shows a test fixture: %s (tiny image or 'fixture' in edition, workflow or provenance)" % img)
    for e in errs:
        print("FAIL: " + e)
    print("check: %d problem(s); prompt %s %s; %d run(s)" % (len(errs), pi["version"], pi["sha256"][:12], len(runs)))
    sys.exit(1 if errs else 0)


PROMPT_HELP = "prompt version, read from prompts/VERSION.md (default: the version PROMPT.md matches)"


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
        p.add_argument("--prompt", metavar="VERSION", help=PROMPT_HELP)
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
    p.add_argument("--prompt", metavar="VERSION", help=PROMPT_HELP)
    p.set_defaults(f=cmd_import)
    p = sub.add_parser("review", help="add a human review to a run")
    p.add_argument("tool"), p.add_argument("run_id"), p.add_argument("--reviewer", required=True)
    for c in CRITERIA:
        p.add_argument("--" + c, type=int), p.add_argument("--%s-why" % c)
    p.set_defaults(f=cmd_review)
    sub.add_parser("build", help="rebuild README.md, results/README.md and tool pages (offline)").set_defaults(f=cmd_build)
    sub.add_parser("check", help="check prompt sync, metadata, paths, reviews, links").set_defaults(f=cmd_check)
    a = ap.parse_args()
    if a.root:
        ROOT = Path(a.root).resolve()
    a.f(a)


if __name__ == "__main__":
    main()
