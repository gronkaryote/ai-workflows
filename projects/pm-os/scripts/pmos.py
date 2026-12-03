#!/usr/bin/env python3
"""PM OS command-line helper.

Standard library only. Python 3.11 or newer.

Commands:
  mode [demo|real]           Show or set the active workspace.
  init                       Make the real workspace folders (keeps files that exist).
  demo [--keep]              Make a fresh demo workspace (Shiftwell) and switch to demo mode.
  new <type> "<title>"       Make a new artifact from a template.
  status [--json]            Print a summary and write <ws>/status.html.
  map                        Write <ws>/artifacts/signal-map.md from artifact links.
  anomalies <csv> --metric <column>   Find unusual days in a daily metric.
  connect --list | --agent <a> --tools <k1,k2> [--write] | --record <k1,k2>
  approve <id> | reject <id> Change an outbox item and log it.
  update --from <folder> [--dry-run]  Update the tool files. Never changes your workspace.
  update --data-only         After `git pull`: add new settings keys and run migrations.
  check                      Look for personal data, secrets and em dashes in committed files.
  validate                   Check the tool files (contracts, templates, registry).
  version                    Show the tool version.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import html
import json
import re
import shutil
import statistics
import subprocess
import sys
from pathlib import Path

if sys.version_info < (3, 11):
    sys.exit("PM OS needs Python 3.11 or newer.")

import tomllib  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SYSTEM = ROOT / "system"
MODE_FILE = ROOT / ".pmos-mode"
TODAY = dt.date.today()

TYPES = {
    "insight": ("INS", ["new", "validated", "rejected", "actioned"]),
    "decision": ("DEC", ["proposed", "decided", "revisit"]),
    "assumption": ("ASM", ["untested", "testing", "validated", "invalidated"]),
    "experiment": ("EXP", ["idea", "designed", "running", "analyzing", "done"]),
    "spec": ("SPEC", ["draft", "review", "approved", "stale"]),
    "prototype": ("PRO", ["building", "testing", "iterating", "handed-off"]),
    "agent-brief": ("BRF", ["queued", "running", "review", "done"]),
    "analysis": ("ANL", ["open", "validated", "dismissed"]),
    "eval": ("EVAL", ["draft", "passing", "failing"]),
    "update": ("UPD", ["draft", "sent"]),
    "plan": ("PLAN", ["draft", "active", "done"]),
    "review": ("REV", ["draft", "final"]),
    "skills": ("SKL", ["draft", "final"]),
    "outbox": ("OUT", ["draft", "approved", "done", "rejected"]),
}
PREFIX_TO_TYPE = {p: t for t, (p, _) in TYPES.items()}

# The 9 PM 2.0 areas from the PM 1.0 vs. PM 2.0 comparison.
AREAS = [
    ("Discovery", "discovery", "insight"),
    ("Customer Signals", "signals", None),
    ("Prototyping", "prototype", "prototype"),
    ("Product Specifications", "living-spec", "spec"),
    ("Execution", "orchestrate", "agent-brief"),
    ("Experimentation", "experiment", "experiment"),
    ("Analytics", "analytics", "analysis"),
    ("Tools", "connectors", None),
    ("Core Skills", "skills-coach", "skills"),
]
EXTRA_MODULES = ["decisions", "assumptions", "evals", "stakeholder-update", "new-role", "weekly-review"]

WS_DIRS = ["config", "sources/calls", "sources/tickets", "sources/usage", "sources/research",
           "sources/releases", "artifacts", "outbox", "overrides", "logs"]

# Paths that `update` replaces. Everything else is user data and is never touched.
MANAGED = ["system", "scripts", "demo", "AGENTS.md", "CLAUDE.md", ".cursor/rules", "README.md", ".gitignore"]


# ---------------------------------------------------------------- helpers

def say(msg: str = "") -> None:
    print(msg)


def fail(msg: str, code: int = 1) -> None:
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(code)


def get_mode() -> str:
    if MODE_FILE.exists():
        m = MODE_FILE.read_text(encoding="utf-8").strip()
        if m in ("demo", "real"):
            return m
    return "real"


def ws_path(mode: str | None = None) -> Path:
    return ROOT / ("demo-workspace" if (mode or get_mode()) == "demo" else "workspace")


def resolve(rel: str, ws: Path | None = None) -> Path:
    """Return the override file if it exists, else the system file. rel is relative to system/."""
    ws = ws or ws_path()
    over = ws / "overrides" / rel
    return over if over.exists() else SYSTEM / rel


def parse_date(v) -> dt.date | None:
    if isinstance(v, dt.date):
        return v
    if not v:
        return None
    try:
        return dt.date.fromisoformat(str(v).strip()[:10])
    except ValueError:
        return None


def parse_value(raw: str):
    raw = raw.strip()
    if raw.startswith("[") and raw.endswith("]"):
        inner = raw[1:-1].strip()
        return [x.strip().strip("'\"") for x in inner.split(",") if x.strip()] if inner else []
    if re.fullmatch(r"-?\d+", raw):
        return int(raw)
    if re.fullmatch(r"-?\d+\.\d+", raw):
        return float(raw)
    return raw.strip("'\"")


def read_front_matter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    data = {}
    for line in text[3:end].splitlines():
        if ":" in line and not line.lstrip().startswith("#"):
            k, v = line.split(":", 1)
            data[k.strip()] = parse_value(v)
    return data


def set_front_matter(path: Path, key: str, value: str) -> None:
    text = path.read_text(encoding="utf-8")
    end = text.find("\n---", 3)
    head, rest = text[:end], text[end:]
    pattern = re.compile(rf"^{re.escape(key)}:.*$", re.M)
    if pattern.search(head):
        head = pattern.sub(f"{key}: {value}", head, count=1)
    else:
        head = head + f"\n{key}: {value}"
    path.write_text(head + rest, encoding="utf-8")


def load_settings(ws: Path) -> dict:
    p = ws / "config" / "settings.toml"
    if not p.exists():
        p = SYSTEM / "defaults" / "settings.toml"
    try:
        return tomllib.loads(p.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as e:
        fail(f"{p} is not valid TOML: {e}")
    return {}


def load_registry(ws: Path) -> dict:
    reg = tomllib.loads((SYSTEM / "connectors" / "registry.toml").read_text(encoding="utf-8"))
    over = ws / "overrides" / "connectors" / "registry.toml"
    if over.exists():
        extra = tomllib.loads(over.read_text(encoding="utf-8"))
        reg.setdefault("connectors", {}).update(extra.get("connectors", {}))
    return reg.get("connectors", {})


def load_artifacts(ws: Path) -> list[dict]:
    items = []
    for base in (ws / "artifacts", ws / "outbox"):
        if not base.exists():
            continue
        for p in sorted(base.rglob("*.md")):
            fm = read_front_matter(p)
            if fm.get("id") and fm.get("type") in TYPES:
                fm["_path"] = p
                items.append(fm)
    return items


def slugify(title: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return s[:50] or "item"


def log_line(ws: Path, name: str, line: str) -> None:
    p = ws / "logs" / name
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


# ---------------------------------------------------------------- mode, init, demo

def cmd_mode(a) -> None:
    if a.value:
        MODE_FILE.write_text(a.value + "\n", encoding="utf-8")
    m = get_mode()
    say(f"Mode: {m}. Active workspace: {ws_path(m).relative_to(ROOT)}/")
    if m == "real" and not (ws_path(m) / "config" / "settings.toml").exists():
        say("The real workspace is not set up. Type `setup` in your agent.")


def init_workspace(ws: Path) -> list[str]:
    made = []
    for d in WS_DIRS:
        p = ws / d
        if not p.exists():
            p.mkdir(parents=True)
            made.append(str(p.relative_to(ROOT)) + "/")
    copies = {
        ws / "config" / "settings.toml": SYSTEM / "defaults" / "settings.toml",
        ws / "config" / "profile.md": SYSTEM / "templates" / "profile.md",
    }
    for dst, src in copies.items():
        if not dst.exists():
            shutil.copyfile(src, dst)
            made.append(str(dst.relative_to(ROOT)))
    terms = ws / "config" / "private-terms.txt"
    if not terms.exists():
        terms.write_text("# One term on each line. `check` fails if a committed file contains a term.\n",
                         encoding="utf-8")
        made.append(str(terms.relative_to(ROOT)))
    state = ws / "config" / ".pmos-state.json"
    if not state.exists():
        state.write_text(json.dumps({"system_version": version(), "migrations_done": []}, indent=2),
                         encoding="utf-8")
    return made


def cmd_init(a) -> None:
    ws = ws_path("real")
    made = init_workspace(ws)
    say("Made:" if made else "The workspace exists. Nothing changed.")
    for m in made:
        say(f"  {m}")


DATE_TOKEN = re.compile(r"\{\{D([+-]\d+)?\}\}")


def fill_dates(text: str) -> str:
    return DATE_TOKEN.sub(lambda m: (TODAY + dt.timedelta(days=int(m.group(1) or 0))).isoformat(), text)


def cmd_demo(a) -> None:
    seed = ROOT / "demo" / "seed"
    ws = ws_path("demo")
    if ws.exists() and a.keep:
        say("Keeping the current demo workspace.")
    else:
        if ws.exists():
            shutil.rmtree(ws)
        shutil.copytree(seed, ws)
        # Dates in the seed are relative to today, so the demo always looks current.
        for p in ws.rglob("*"):
            if p.is_file() and p.suffix in (".md", ".csv", ".toml", ".txt", ".json"):
                p.write_text(fill_dates(p.read_text(encoding="utf-8")), encoding="utf-8")
        for d in WS_DIRS:
            (ws / d).mkdir(parents=True, exist_ok=True)
        say(f"Made a fresh demo workspace: {ws.relative_to(ROOT)}/ (Shiftwell, made-up data)")
    MODE_FILE.write_text("demo\n", encoding="utf-8")
    say("Mode: demo.")
    build_status(ws, quiet=False)
    say("Next: read demo/TOUR.md, or ask your agent to `run discovery`.")


# ---------------------------------------------------------------- new artifact

def next_id(ws: Path, typ: str) -> str:
    prefix = TYPES[typ][0]
    n = 0
    for it in load_artifacts(ws):
        m = re.fullmatch(rf"{prefix}-(\d+)", str(it.get("id")))
        if m:
            n = max(n, int(m.group(1)))
    return f"{prefix}-{n + 1:03d}"


def cmd_new(a) -> None:
    typ = a.type
    if typ not in TYPES:
        fail(f"Unknown type '{typ}'. Use one of: {', '.join(TYPES)}")
    ws = ws_path()
    if not ws.exists():
        fail("No active workspace. Type `setup` or `demo` first.")
    aid = next_id(ws, typ)
    tpl = resolve(f"templates/{typ}.md", ws).read_text(encoding="utf-8")
    text = tpl.replace("{{ID}}", aid).replace("{{TITLE}}", a.title).replace("{{DATE}}", TODAY.isoformat())
    folder = ws / "outbox" if typ == "outbox" else ws / "artifacts" / typ
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{aid}-{slugify(a.title)}.md"
    path.write_text(text, encoding="utf-8")
    if typ == "prototype":
        (folder / aid / "notes").mkdir(parents=True, exist_ok=True)
    say(f"{aid} {path.relative_to(ROOT)}")


# ---------------------------------------------------------------- status data

def risk(it: dict) -> int:
    try:
        return int(it.get("impact", 0)) * (6 - int(it.get("evidence", 0)))
    except (TypeError, ValueError):
        return 0


def compute(ws: Path) -> dict:
    settings = load_settings(ws)
    cad = settings.get("cadence", {})
    stale_days = int(cad.get("spec_stale_days", 30))
    arts = load_artifacts(ws)
    by_type: dict[str, list] = {t: [] for t in TYPES}
    for it in arts:
        by_type[it["type"]].append(it)
    ids = {it["id"] for it in arts}

    due = []
    for it in by_type["decision"]:
        rb = parse_date(it.get("review_by"))
        if it.get("status") == "decided" and rb and rb <= TODAY:
            due.append((it, f"Decision review was due {rb.isoformat()}"))
        if it.get("status") == "proposed":
            due.append((it, "Decision waits for the decider"))
    for it in by_type["spec"]:
        up = parse_date(it.get("updated"))
        if it.get("status") == "stale" or (up and (TODAY - up).days > stale_days and it.get("status") != "draft"):
            it["_stale"] = True
            it["_view"] = "stale"
            due.append((it, f"Spec is stale (not updated for {(TODAY - up).days if up else '?'} days)"))
    for it in by_type["agent-brief"]:
        if it.get("status") == "review":
            due.append((it, "Agent output waits for your check"))
    for it in by_type["outbox"]:
        if it.get("status") == "draft":
            due.append((it, f"Write to {it.get('tool') or 'a tool'} waits for `approve {it['id']}`"))
    for it in by_type["experiment"]:
        if it.get("status") == "analyzing":
            due.append((it, "Experiment results wait for a conclusion"))

    changed = sorted([it for it in arts if (parse_date(it.get("updated")) or dt.date.min) >= TODAY - dt.timedelta(days=7)],
                     key=lambda x: str(x.get("updated")), reverse=True)

    gaps = signal_gaps(arts, ids)
    skills = sorted(by_type["skills"], key=lambda x: str(x.get("created")))
    reg = load_registry(ws)
    selected = settings.get("connectors", {}).get("selected", [])
    disabled = set(settings.get("modules", {}).get("disabled", []))

    areas = []
    for name, module, typ in AREAS:
        if typ:
            items = by_type[typ]
            count = len(items)
            attention = any(i.get("_stale") or i.get("status") in ("review", "analyzing", "failing") for i in items)
        elif module == "signals":
            count = sum(len(i.get("links") or []) for i in arts)
            attention = bool(gaps)
        else:
            count = len(selected)
            attention = False
        state = "off" if module in disabled else ("attention" if attention else ("active" if count else "empty"))
        areas.append({"area": name, "module": module, "count": count, "state": state})

    return {
        "mode": get_mode() if ws == ws_path() else ("demo" if ws.name == "demo-workspace" else "real"),
        "today": TODAY.isoformat(),
        "product": settings.get("profile", {}).get("product_name") or "Your product",
        "settings": settings,
        "artifacts": arts,
        "by_type": by_type,
        "due": due,
        "changed": changed,
        "gaps": gaps,
        "skills": skills[-1] if skills else None,
        "registry": reg,
        "selected": selected,
        "areas": areas,
        "disabled": sorted(disabled),
    }


def signal_gaps(arts: list[dict], ids: set) -> list[tuple[str, str]]:
    inbound: dict[str, set] = {}
    for it in arts:
        for l in it.get("links") or []:
            inbound.setdefault(l, set()).add(it["id"])
    def neighbors(it):
        return set(it.get("links") or []) | inbound.get(it["id"], set())
    gaps = []
    for it in arts:
        t, n = it["type"], neighbors(it)
        types = {PREFIX_TO_TYPE.get(x.split("-")[0]) for x in n}
        for l in it.get("links") or []:
            if l not in ids:
                gaps.append((it["id"], f"Broken link to {l}"))
        if t == "insight" and it.get("status") != "rejected" and not types & {"assumption", "experiment", "decision", "spec"}:
            gaps.append((it["id"], "Orphan insight: no assumption, experiment, decision or spec uses it"))
        if t == "decision" and not types & {"insight", "analysis", "experiment"}:
            gaps.append((it["id"], "Unsupported decision: no insight, analysis or experiment link"))
        if t == "spec" and not types & {"insight", "decision"}:
            gaps.append((it["id"], "Unsupported spec: no insight or decision link"))
    return gaps


# ---------------------------------------------------------------- status output

def cmd_status(a) -> None:
    ws = ws_path()
    if not ws.exists():
        fail("No active workspace. Type `setup` or `demo` first.")
    if a.json:
        d = compute(ws)
        out = {
            "mode": d["mode"], "today": d["today"], "product": d["product"],
            "counts": {t: {s: sum(1 for i in v if i.get("status") == s) for s in TYPES[t][1]} for t, v in d["by_type"].items()},
            "due": [{"id": i["id"], "title": i.get("title"), "reason": r} for i, r in d["due"]],
            "changed_7_days": [{"id": i["id"], "type": i["type"], "title": i.get("title"), "status": i.get("status")} for i in d["changed"]],
            "signal_gaps": [{"id": i, "gap": g} for i, g in d["gaps"]],
            "top_risks": [{"id": i["id"], "title": i.get("title"), "risk": risk(i)} for i in
                          sorted([x for x in d["by_type"]["assumption"] if x.get("status") == "untested"], key=risk, reverse=True)[:3]],
            "areas": d["areas"],
            "connectors_selected": d["selected"],
        }
        print(json.dumps(out, indent=2, default=str))
        return
    build_status(ws, quiet=False)


def build_status(ws: Path, quiet: bool = True) -> Path:
    d = compute(ws)
    out = ws / "status.html"
    out.write_text(render_html(d), encoding="utf-8")
    if not quiet:
        bt = d["by_type"]
        say(f"PM OS status: {d['product']} ({d['mode']} mode) on {d['today']}")
        say(f"  Insights: {len(bt['insight'])}   Decisions: {len(bt['decision'])}   "
            f"Experiments running: {sum(1 for x in bt['experiment'] if x.get('status') == 'running')}   "
            f"Specs: {len(bt['spec'])}   Briefs: {len(bt['agent-brief'])}")
        say(f"  Needs you: {len(d['due'])}   Signal gaps: {len(d['gaps'])}   Changed in 7 days: {len(d['changed'])}")
        for it, reason in d["due"][:8]:
            say(f"   - {it['id']}: {reason}")
        say(f"Visual status: {out.relative_to(ROOT)} (open it in a browser)")
    return out


def esc(v) -> str:
    return html.escape(str(v if v is not None else ""))


def rel_link(d_path: Path, ws: Path) -> str:
    try:
        return esc(d_path.relative_to(ws).as_posix())
    except ValueError:
        return "#"


def board(items: list[dict], states: list[str], ws: Path) -> str:
    cols = []
    for s in states:
        cards = "".join(
            f'<a class="card" href="{rel_link(i["_path"], ws)}"><b>{esc(i["id"])}</b><span>{esc(i.get("title"))}</span>'
            f'{"<em>" + esc(i.get("result")) + "</em>" if i.get("result") else ""}</a>'
            for i in items if i.get("_view", i.get("status")) == s)
        n = sum(1 for i in items if i.get("_view", i.get("status")) == s)
        cols.append(f'<div class="col"><h4>{esc(s)} <small>{n}</small></h4>{cards or "<p class=muted>None</p>"}</div>')
    return f'<div class="board">{"".join(cols)}</div>'


def risk_svg(items: list[dict]) -> str:
    w, h, pad = 360, 260, 36
    parts = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="Assumption risk map">',
             f'<rect x="{pad}" y="10" width="{(w - pad - 10) / 2}" height="{(h - pad - 10) / 2}" class="hot"/>']
    for i in range(1, 6):
        x = pad + (i - 0.5) * (w - pad - 10) / 5
        y = 10 + (5 - i + 0.5) * (h - pad - 10) / 5
        parts.append(f'<text x="{x}" y="{h - 18}" class="ax">{i}</text><text x="{pad - 14}" y="{y + 4}" class="ax">{i}</text>')
    parts.append(f'<text x="{pad + (w - pad) / 2 - 40}" y="{h - 2}" class="ax">evidence (low to high)</text>')
    parts.append(f'<text x="10" y="{10 + (h - pad) / 2}" class="ax" transform="rotate(-90 10 {10 + (h - pad) / 2})">impact</text>')
    seen: dict[tuple, int] = {}
    for it in items:
        try:
            ev, im = int(it.get("evidence", 0)), int(it.get("impact", 0))
        except (TypeError, ValueError):
            continue
        if not (1 <= ev <= 5 and 1 <= im <= 5):
            continue
        k = (ev, im)
        off = seen.get(k, 0)
        seen[k] = off + 1
        x = pad + (ev - 0.5) * (w - pad - 10) / 5 + off * 9 - 4
        y = 10 + (5 - im + 0.5) * (h - pad - 10) / 5 + off * 6
        cls = {"validated": "ok", "invalidated": "bad", "testing": "warn"}.get(it.get("status"), "dot")
        parts.append(f'<circle cx="{x}" cy="{y}" r="7" class="{cls}"><title>{esc(it["id"])}: {esc(it.get("title"))} ({esc(it.get("status"))}, risk {risk(it)})</title></circle>')
        parts.append(f'<text x="{x + 9}" y="{y + 4}" class="lbl">{esc(it["id"])}</text>')
    parts.append("</svg>")
    return "".join(parts)


TRACE_COLS = ["insight", "analysis", "assumption", "experiment", "decision", "spec", "prototype", "agent-brief"]


def trace_svg(arts: list[dict]) -> str:
    cols = {t: [a for a in arts if a["type"] == t] for t in TRACE_COLS}
    cols = {t: v for t, v in cols.items() if v}
    if not cols:
        return "<p class=muted>No artifacts yet.</p>"
    colw, rowh, top = 128, 30, 34
    rows = max(len(v) for v in cols.values())
    w, h = colw * len(cols) + 20, top + rows * rowh + 10
    pos = {}
    parts = [f'<svg viewBox="0 0 {w} {h}" class="trace" role="img" aria-label="Signal trace">']
    for ci, (t, items) in enumerate(cols.items()):
        x = 10 + ci * colw
        parts.append(f'<text x="{x}" y="18" class="colh">{esc(t)}</text>')
        for ri, it in enumerate(items):
            pos[it["id"]] = (x, top + ri * rowh)
    for it in arts:
        for l in it.get("links") or []:
            if it["id"] in pos and l in pos:
                (x1, y1), (x2, y2) = pos[l], pos[it["id"]]
                if x1 > x2:
                    (x1, y1), (x2, y2) = (x2, y2), (x1, y1)
                parts.append(f'<path d="M{x1 + 100} {y1 + 11} C{x1 + 118} {y1 + 11},{x2 - 18} {y2 + 11},{x2} {y2 + 11}" class="edge"/>')
    for it in arts:
        if it["id"] in pos:
            x, y = pos[it["id"]]
            parts.append(f'<g><rect x="{x}" y="{y}" width="100" height="22" rx="5" class="node s-{esc(it.get("status"))}"/>'
                         f'<text x="{x + 6}" y="{y + 15}" class="nid">{esc(it["id"])}</text>'
                         f'<title>{esc(it.get("title"))} ({esc(it.get("status"))})</title></g>')
    parts.append("</svg>")
    return "".join(parts)


def render_html(d: dict) -> str:
    bt, ws = d["by_type"], ws_path(d["mode"])
    tiles = [
        ("Insights", len(bt["insight"]), "discovery"),
        ("Open decisions", sum(1 for x in bt["decision"] if x.get("status") in ("proposed", "revisit")), "decisions"),
        ("Experiments running", sum(1 for x in bt["experiment"] if x.get("status") == "running"), "experiment"),
        ("Stale specs", sum(1 for x in bt["spec"] if x.get("_stale")), "living-spec"),
        ("Pending approvals", sum(1 for x in bt["outbox"] if x.get("status") == "draft"), "approval"),
        ("Signal gaps", len(d["gaps"]), "signals"),
    ]
    tiles_html = "".join(f'<div class="tile"><div class="num">{n}</div><div class="lab">{esc(l)}</div><div class="mod">{esc(m)}</div></div>' for l, n, m in tiles)
    areas_html = "".join(
        f'<div class="area st-{a["state"]}"><span class="dot"></span><b>{esc(a["area"])}</b>'
        f'<span class="muted">run {esc(a["module"])}</span><span class="cnt">{a["count"]}</span></div>' for a in d["areas"])
    due_html = "".join(f'<li><a href="{rel_link(i["_path"], ws)}"><b>{esc(i["id"])}</b></a> {esc(i.get("title"))}<br><small>{esc(r)}</small></li>' for i, r in d["due"]) or "<li class=muted>Nothing waits for you.</li>"
    ch_html = "".join(f'<li><b>{esc(i["id"])}</b> {esc(i.get("title"))} <span class="pill">{esc(i.get("status"))}</span></li>' for i in d["changed"][:12]) or "<li class=muted>No changes in 7 days.</li>"
    gaps_html = "".join(f"<li><b>{esc(i)}</b> {esc(g)}</li>" for i, g in d["gaps"]) or "<li class=muted>No gaps.</li>"
    sk = d["skills"]
    skill_rows = ""
    for key, label in [("product_judgment", "Product judgment"), ("ai_fluency", "AI fluency"), ("prototyping", "Prototyping"),
                       ("agent_orchestration", "Agent orchestration"), ("systems_thinking", "Systems thinking")]:
        v = int(sk.get(key, 0)) if sk else 0
        skill_rows += f'<div class="bar"><span>{label}</span><div class="track"><div class="fill" style="width:{v * 25}%"></div></div><b>{v}/4</b></div>'
    reg_rows = ""
    for key, c in sorted(d["registry"].items(), key=lambda kv: (kv[1].get("tier", 9), kv[0])):
        sel = key in d["selected"]
        reg_rows += (f'<tr class="{"sel" if sel else ""}"><td>{esc(c.get("name"))}</td><td>{esc(c.get("category"))}</td>'
                     f'<td>Tier {esc(c.get("tier"))}</td><td>{"connected" if sel else "not connected"}</td></tr>')
    demo_banner = '<div class="banner">Demo mode: Shiftwell is a made-up product. All data is made up.</div>' if d["mode"] == "demo" else ""
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>PM OS Status</title>
<style>
:root {{ --bg:#f7f7f5; --panel:#fff; --ink:#1d1f23; --muted:#6b7078; --line:#e3e4e8; --accent:#2f5bd3;
  --ok:#1f8a4c; --warn:#c98a00; --bad:#c23b3b; --soft:#eef2fd; --hot:#fdeeee; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg:#14161a; --panel:#1c1f25; --ink:#e8e9ec; --muted:#9aa0a9;
  --line:#2c3038; --accent:#7f9cff; --ok:#4cc47f; --warn:#e2b23c; --bad:#ef6b6b; --soft:#232a3d; --hot:#3a2326; }} }}
* {{ box-sizing:border-box }} body {{ margin:0; background:var(--bg); color:var(--ink); font:14px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif }}
main {{ max-width:1200px; margin:0 auto; padding:20px 16px 48px }}
header {{ display:flex; flex-wrap:wrap; align-items:baseline; gap:12px; margin-bottom:12px }} h1 {{ font-size:22px; margin:0 }}
h2 {{ font-size:15px; margin:0 0 10px }} h4 {{ margin:0 0 8px; font-size:12px; text-transform:uppercase; letter-spacing:.04em; color:var(--muted) }}
.muted {{ color:var(--muted) }} .pill {{ font-size:11px; padding:1px 7px; border-radius:99px; background:var(--soft); color:var(--accent) }}
.banner {{ background:var(--soft); color:var(--accent); padding:8px 12px; border-radius:8px; margin-bottom:14px; font-weight:600 }}
.grid {{ display:grid; gap:14px; grid-template-columns:repeat(auto-fit,minmax(320px,1fr)); margin-bottom:14px }}
.panel {{ background:var(--panel); border:1px solid var(--line); border-radius:10px; padding:14px; min-width:0 }}
.tiles {{ display:grid; gap:10px; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); margin-bottom:14px }}
.tile {{ background:var(--panel); border:1px solid var(--line); border-radius:10px; padding:12px }}
.num {{ font-size:28px; font-weight:700 }} .lab {{ font-weight:600 }} .mod {{ font-size:11px; color:var(--muted) }}
.areas {{ display:grid; gap:8px; grid-template-columns:repeat(auto-fit,minmax(210px,1fr)) }}
.area {{ display:grid; grid-template-columns:14px 1fr auto; grid-template-rows:auto auto; column-gap:8px; padding:10px; border:1px solid var(--line); border-radius:8px }}
.area .muted {{ grid-column:2; font-size:12px }} .area .cnt {{ grid-row:1 / 3; grid-column:3; align-self:center; font-size:20px; font-weight:700 }}
.dot {{ width:10px; height:10px; border-radius:50%; margin-top:5px; background:var(--line) }}
.st-active .dot {{ background:var(--ok) }} .st-attention .dot {{ background:var(--warn) }} .st-off {{ opacity:.45 }}
ul {{ margin:0; padding-left:18px }} li {{ margin:4px 0 }} a {{ color:var(--accent); text-decoration:none }}
.board {{ display:grid; gap:8px; grid-auto-flow:column; grid-auto-columns:minmax(130px,1fr); overflow-x:auto }}
.col {{ background:var(--bg); border-radius:8px; padding:8px; min-height:80px }}
.card {{ display:block; background:var(--panel); border:1px solid var(--line); border-radius:6px; padding:6px 8px; margin-bottom:6px; color:var(--ink) }}
.card b {{ display:block; font-size:12px; color:var(--accent) }} .card span {{ font-size:12px }} .card em {{ display:block; font-size:11px; color:var(--muted) }}
svg {{ width:100%; height:auto }} .hot {{ fill:var(--hot) }} .ax,.lbl {{ font-size:10px; fill:var(--muted) }}
circle.dot {{ fill:var(--accent) }} circle.ok {{ fill:var(--ok) }} circle.bad {{ fill:var(--bad) }} circle.warn {{ fill:var(--warn) }}
.trace-wrap {{ overflow-x:auto }} .trace {{ min-width:640px }} .colh {{ font-size:11px; font-weight:700; fill:var(--muted); text-transform:uppercase }}
.edge {{ fill:none; stroke:var(--accent); stroke-opacity:.45; stroke-width:1.4 }}
.node {{ fill:var(--soft); stroke:var(--accent); stroke-width:1 }} .nid {{ font-size:11px; fill:var(--ink); font-weight:600 }}
.s-stale,.s-failing,.s-invalidated,.s-rejected {{ stroke:var(--bad) }} .s-validated,.s-done,.s-approved,.s-decided,.s-passing {{ stroke:var(--ok) }}
.bar {{ display:grid; grid-template-columns:150px 1fr 36px; gap:8px; align-items:center; margin:6px 0 }}
.track {{ height:10px; background:var(--bg); border-radius:99px; overflow:hidden }} .fill {{ height:100%; background:var(--accent) }}
table {{ width:100%; border-collapse:collapse; font-size:13px }} td {{ padding:5px 6px; border-top:1px solid var(--line) }}
tr.sel td {{ font-weight:600 }} .legend span {{ margin-right:12px; font-size:12px }}
@media (max-width:560px) {{ .bar {{ grid-template-columns:110px 1fr 32px }} .grid {{ grid-template-columns:1fr }} }}
</style></head><body><main>
{demo_banner}
<header><h1>PM OS: {esc(d['product'])}</h1><span class="muted">Status on {esc(d['today'])}</span><span class="pill">{esc(d['mode'])} mode</span></header>
<div class="tiles">{tiles_html}</div>
<section class="panel" style="margin-bottom:14px"><h2>PM 2.0 coverage</h2>
<p class="legend muted"><span>Green: active</span><span>Amber: needs attention</span><span>Gray: not used yet</span></p>
<div class="areas">{areas_html}</div></section>
<div class="grid">
<section class="panel"><h2>Needs you</h2><ul>{due_html}</ul></section>
<section class="panel"><h2>Changed in the last 7 days</h2><ul>{ch_html}</ul></section>
</div>
<div class="grid">
<section class="panel"><h2>Experiments</h2>{board(bt['experiment'], TYPES['experiment'][1], ws)}</section>
<section class="panel"><h2>Agent briefs (Execution)</h2>{board(bt['agent-brief'], TYPES['agent-brief'][1], ws)}</section>
</div>
<div class="grid">
<section class="panel"><h2>Assumption risk map</h2><p class="muted">Top left (shaded) is high impact with low evidence. Test these first.</p>{risk_svg(bt['assumption'])}</section>
<section class="panel"><h2>Core skills</h2><p class="muted">{esc(sk['id'] + ': ' + str(sk.get('title'))) if sk else 'No skills check yet. Run skills-coach.'}</p>{skill_rows}</section>
</div>
<section class="panel" style="margin-bottom:14px"><h2>Signal trace</h2><p class="muted">Each line is a link between artifacts. Follow a spec back to the customer evidence.</p>
<div class="trace-wrap">{trace_svg(d['artifacts'])}</div><h4 style="margin-top:12px">Gaps</h4><ul>{gaps_html}</ul></section>
<div class="grid">
<section class="panel"><h2>Specs</h2>{board(bt['spec'], TYPES['spec'][1], ws)}</section>
<section class="panel"><h2>Connectors</h2><table>{reg_rows}</table></section>
</div>
<p class="muted">Made by <code>python3 scripts/pmos.py status</code>. Run it again to refresh this page.</p>
</main></body></html>
"""


# ---------------------------------------------------------------- signal map

def cmd_map(a) -> None:
    ws = ws_path()
    arts = load_artifacts(ws)
    arts = [x for x in arts if x["type"] != "outbox"]
    ids = {x["id"] for x in arts}
    inbound: dict[str, list] = {}
    for it in arts:
        for l in it.get("links") or []:
            inbound.setdefault(l, []).append(it["id"])
    lines = ["# Signal Map", "",
             f"Made by `python3 scripts/pmos.py map` on {TODAY.isoformat()}. Do not edit the table. Edit the `links` field in the artifacts.", "",
             "| ID | Type | Title | Status | Uses (links) | Used by |", "|---|---|---|---|---|---|"]
    order = {t: i for i, t in enumerate(TRACE_COLS)}
    for it in sorted(arts, key=lambda x: (order.get(x["type"], 99), x["id"])):
        lines.append(f"| {it['id']} | {it['type']} | {it.get('title', '')} | {it.get('status', '')} | "
                     f"{', '.join(it.get('links') or []) or '-'} | {', '.join(sorted(inbound.get(it['id'], []))) or '-'} |")
    gaps = signal_gaps(arts, ids)
    lines += ["", "## Gaps", ""] + ([f"- **{i}**: {g}" for i, g in gaps] or ["None."])
    out = ws / "artifacts" / "signal-map.md"
    keep = ""
    if out.exists():
        old = out.read_text(encoding="utf-8")
        i = old.find("## Signal health")
        if i != -1:
            keep = "\n" + old[i:]
    out.write_text("\n".join(lines) + "\n" + (keep or "\n## Signal health\n\n<The agent writes a short summary here.>\n"), encoding="utf-8")
    say(f"Wrote {out.relative_to(ROOT)}: {len(arts)} artifacts, {len(gaps)} gaps.")


# ---------------------------------------------------------------- anomalies

def cmd_anomalies(a) -> None:
    p = Path(a.csv)
    if not p.is_absolute():
        cand = ws_path() / a.csv
        p = cand if cand.exists() else Path.cwd() / a.csv
    if not p.exists():
        fail(f"File not found: {a.csv}")
    with p.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows or a.metric not in rows[0] or a.date_col not in rows[0]:
        fail(f"Columns not found. The file has: {', '.join(rows[0].keys()) if rows else 'no rows'}")
    series = []
    for r in rows:
        try:
            series.append((r[a.date_col], float(r[a.metric])))
        except ValueError:
            continue
    series.sort()
    found = []
    for i in range(a.window, len(series)):
        prev = [v for _, v in series[i - a.window:i]]
        mean, sd = statistics.mean(prev), statistics.pstdev(prev)
        if sd == 0:
            continue
        z = (series[i][1] - mean) / sd
        if abs(z) >= a.z:
            found.append((series[i][0], series[i][1], mean, z))
    say(f"{p.name}: {a.metric}, {len(series)} days, window {a.window}, threshold |z| >= {a.z}")
    if not found:
        say("No anomalies found.")
    for day, v, mean, z in found:
        say(f"  {day}: {v:g} (14-day mean {mean:.1f}, z = {z:+.1f}) {'DROP' if z < 0 else 'SPIKE'}")


# ---------------------------------------------------------------- connect

def cmd_connect(a) -> None:
    ws = ws_path()
    reg = load_registry(ws)
    if a.list or not (a.tools or a.record):
        say(f"{'Key':18} {'Tool':30} {'Tier':5} {'Address or install name'}")
        for k, c in sorted(reg.items(), key=lambda kv: (kv[1].get("tier", 9), kv[0])):
            target = c.get("readonly_url") or c.get("url") or f"printing-press: {c.get('printing_press')}"
            say(f"{k:18} {c.get('name', ''):30} {c.get('tier', ''):<5} {target}")
        say("\nTier 1: official MCP (source in registry.toml). Tier 2: Printing Press CLI (community-made).")
        say("Not listed: use file exports in <ws>/sources/. Do not guess an address.")
        if get_mode() == "demo":
            say("\nDemo mode reads local files. No connector is needed.")
        return
    if a.record:
        keys = [k.strip() for k in a.record.split(",") if k.strip()]
        bad = [k for k in keys if k not in reg]
        if bad:
            fail(f"Not in the registry: {', '.join(bad)}")
        p = ws / "config" / "settings.toml"
        if not p.exists():
            fail("No settings.toml. Run setup first.")
        text = p.read_text(encoding="utf-8")
        cur = tomllib.loads(text).get("connectors", {}).get("selected", [])
        new = sorted(set(cur) | set(keys))
        text = re.sub(r"(?m)^selected\s*=.*$", "selected = " + json.dumps(new), text, count=1)
        p.write_text(text, encoding="utf-8")
        say(f"Saved connectors.selected = {new}")
        return
    if get_mode() == "demo" and a.write:
        fail("Demo mode does not connect tools. Type `real` first.")
    keys = [k.strip() for k in a.tools.split(",") if k.strip()]
    servers, tier2, missing = {}, [], []
    for k in keys:
        c = reg.get(k)
        if not c:
            missing.append(k)
            continue
        if c.get("tier") == 1 and c.get("url"):
            url = c["url"] if a.allow_write_url else (c.get("readonly_url") or c["url"])
            servers[k] = url
        elif c.get("printing_press"):
            tier2.append((k, c["printing_press"]))
    for k in missing:
        say(f"{k}: not in the registry. No address. See system/connectors/README.md to add an official one.")
    agent = a.agent or "claude"
    if servers:
        if agent == "claude":
            write_json_servers(ROOT / ".mcp.json", {k: {"type": "http", "url": u} for k, u in servers.items()}, a.write)
            say("Sign in: start `claude` in this folder, type /mcp, select each server, then sign in.")
        elif agent == "cursor":
            write_json_servers(ROOT / ".cursor" / "mcp.json", {k: {"url": u} for k, u in servers.items()}, a.write)
            say("Sign in: open Cursor Settings, then MCP. Select Connect or Login for each server.")
        elif agent == "codex":
            say("Run these commands (check with `codex mcp add --help` if your version differs):")
            for k, u in servers.items():
                say(f"  codex mcp add {k} --url {u}")
            say("Then sign in: codex mcp login <name>")
            say("Or add to ~/.codex/config.toml:")
            for k, u in servers.items():
                say(f'  [mcp_servers.{k}]\n  url = "{u}"')
        else:
            say("Add these streamable HTTP MCP servers to your agent's MCP config:")
            for k, u in servers.items():
                say(f"  {k}: {u}")
    for k, name in tier2:
        say(f"{k}: no official MCP in the registry. Tier 2 (community-made CLI):")
        say(f"  npx -y @mvanhorn/printing-press-library install {name}")
        say("  Then read `<cli> --help` for the API key variable. Keep the key in your shell, not in this project.")
    if servers and not a.write and agent in ("claude", "cursor"):
        say("\nNothing written. Add --write to write the config file.")


def write_json_servers(path: Path, entries: dict, write: bool) -> None:
    data = {}
    if path.exists():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            fail(f"{path} is not valid JSON. Fix it or move it, then try again.")
    data.setdefault("mcpServers", {}).update(entries)
    text = json.dumps(data, indent=2) + "\n"
    if write:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        say(f"Wrote {path.relative_to(ROOT)} (git ignores this file).")
    else:
        say(f"Would write {path.relative_to(ROOT)}:\n{text}")


# ---------------------------------------------------------------- approve / reject

def find_outbox(ws: Path, oid: str) -> Path:
    hits = list((ws / "outbox").glob(f"{oid}*.md"))
    if len(hits) != 1:
        fail(f"No single outbox item with ID {oid}.")
    return hits[0]


def cmd_approve(a, decision: str) -> None:
    ws = ws_path()
    p = find_outbox(ws, a.id)
    fm = read_front_matter(p)
    if fm.get("status") != "draft":
        fail(f"{a.id} has status '{fm.get('status')}'. Only a draft can be approved or rejected.")
    set_front_matter(p, "status", decision)
    set_front_matter(p, "updated", TODAY.isoformat())
    stamp = dt.datetime.now().isoformat(timespec="seconds")
    log_line(ws, "approvals.md", f"- {stamp} {decision.upper()} {a.id} tool={fm.get('tool')} title=\"{fm.get('title')}\"")
    say(f"{a.id}: {decision}. Logged in {(ws / 'logs' / 'approvals.md').relative_to(ROOT)}.")
    if decision == "approved":
        if get_mode() == "demo":
            say("Demo mode: no tool is called. In real mode, the agent does the write now.")
        else:
            say("The agent can now do this one write exactly as the payload says.")


# ---------------------------------------------------------------- update

def version(root: Path = ROOT) -> str:
    p = root / "system" / "VERSION"
    return p.read_text(encoding="utf-8").strip() if p.exists() else "0.0.0"


def merge_settings(ws: Path, defaults_path: Path, dry: bool) -> list[str]:
    """Add keys that are new in the defaults. Never change a user value."""
    p = ws / "config" / "settings.toml"
    if not p.exists():
        return []
    user_text = p.read_text(encoding="utf-8")
    user = tomllib.loads(user_text)
    new = tomllib.loads(defaults_path.read_text(encoding="utf-8"))
    added = []
    for key, val in new.items():
        if isinstance(val, dict):
            if key not in user:
                block = f"\n[{key}]\n" + "".join(f"{k} = {json.dumps(v) if not isinstance(v, bool) else str(v).lower()}\n" for k, v in val.items())
                user_text += block
                added.append(f"[{key}]")
                continue
            for k, v in val.items():
                if k not in user[key]:
                    line = f"{k} = {json.dumps(v) if not isinstance(v, bool) else str(v).lower()}"
                    user_text = re.sub(rf"(?m)^\[{re.escape(key)}\]\s*$", lambda m: m.group(0) + "\n" + line, user_text, count=1)
                    added.append(f"{key}.{k}")
        elif key not in user and key != "schema_version":
            user_text = f"{key} = {json.dumps(val)}\n" + user_text
            added.append(key)
    if added and not dry:
        tomllib.loads(user_text)  # make sure it is still valid
        p.write_text(user_text, encoding="utf-8")
    return added


def update_data(dry: bool, defaults_root: Path, changed_system: set) -> None:
    for mode in ("real", "demo"):
        ws = ws_path(mode)
        if not ws.exists():
            continue
        added = merge_settings(ws, defaults_root / "system" / "defaults" / "settings.toml", dry)
        if added:
            say(f"  {ws.name}: new settings keys added: {', '.join(added)}")
        if not dry:
            run_migrations(ws)
        over = ws / "overrides"
        if over.exists():
            for f in over.rglob("*"):
                if f.is_file() and (changed_system is None or f.relative_to(over).as_posix() in changed_system):
                    say(f"  CHECK: your override {f.relative_to(ROOT)} replaces a system file. Compare it with the new file.")


def cmd_update(a) -> None:
    if a.data_only:
        say(f"Update workspace data for PM OS {version()} (settings keys and migrations)")
        update_data(a.dry_run, ROOT, None)
        say("Done. Your values and files were not replaced.")
        return
    if not a.source:
        fail("Give --from <folder of the new version>, or --data-only after `git pull`.")
    src = Path(a.source).resolve()
    if not (src / "system" / "VERSION").exists() or not (src / "scripts" / "pmos.py").exists():
        fail(f"{src} is not a PM OS folder (no system/VERSION or scripts/pmos.py).")
    if src == ROOT:
        fail("The source is this folder. Give the folder of the new version.")
    old_v, new_v = version(), version(src)
    say(f"Update PM OS {old_v} -> {new_v}" + (" (dry run, nothing changes)" if a.dry_run else ""))
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    backup = ROOT / ".pmos-backups" / f"{old_v}-{stamp}"
    # Find overrides that point at system files that change in this update.
    changed_system = set()
    for f in (src / "system").rglob("*"):
        if f.is_file():
            rel = f.relative_to(src / "system")
            mine = SYSTEM / rel
            if not mine.exists() or mine.read_bytes() != f.read_bytes():
                changed_system.add(rel.as_posix())
    for rel in MANAGED:
        s, d = src / rel, ROOT / rel
        if not s.exists():
            continue
        say(f"  replace {rel}")
        if a.dry_run:
            continue
        if d.exists():
            (backup / rel).parent.mkdir(parents=True, exist_ok=True)
            (shutil.copytree if d.is_dir() else shutil.copy2)(d, backup / rel)
            shutil.rmtree(d) if d.is_dir() else d.unlink()
        (shutil.copytree if s.is_dir() else shutil.copy2)(s, d)
    if not a.dry_run:
        say(f"Backup of the old tool files: {backup.relative_to(ROOT)}/")
    update_data(a.dry_run, src if a.dry_run else ROOT, changed_system)
    say("Your workspace files were not replaced. Done." if not a.dry_run else "Dry run done.")


def run_migrations(ws: Path) -> None:
    state_p = ws / "config" / ".pmos-state.json"
    state = json.loads(state_p.read_text(encoding="utf-8")) if state_p.exists() else {"migrations_done": []}
    mig_dir = SYSTEM / "migrations"
    for m in sorted(mig_dir.glob("[0-9][0-9][0-9]_*.py")) if mig_dir.exists() else []:
        if m.name in state.get("migrations_done", []):
            continue
        ns: dict = {}
        exec(compile(m.read_text(encoding="utf-8"), str(m), "exec"), ns)
        msg = ns["migrate"](ws)
        say(f"  migration {m.name}: {msg}")
        state.setdefault("migrations_done", []).append(m.name)
    state["system_version"] = version()
    state_p.parent.mkdir(parents=True, exist_ok=True)
    state_p.write_text(json.dumps(state, indent=2), encoding="utf-8")


# ---------------------------------------------------------------- check and validate

SECRET_PATTERNS = [
    ("API key (sk-)", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}")),
    ("Slack token", re.compile(r"\bxox[abpr]-[A-Za-z0-9-]{10,}")),
    ("AWS key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
]
EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\b")
SAFE_EMAIL = re.compile(r"@(example\.(com|org|net)|users\.noreply\.github\.com|anthropic\.com)$", re.I)
PHONE = re.compile(r"(\(\d{3}\)\s?\d{3}-\d{4}|\+\d{1,3}[ .-]\d{2,4}[ .-]\d{3}[ .-]\d{3,4})")
TEXT_EXT = {".md", ".txt", ".toml", ".py", ".json", ".csv", ".html", ".mdc", ".yaml", ".yml", ""}


def committed_files() -> list[Path]:
    try:
        out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=ROOT,
                             capture_output=True, text=True, check=True).stdout.split("\n")
        return [ROOT / f for f in out if f and (ROOT / f).is_file()]
    except (OSError, subprocess.CalledProcessError):
        skip = {"workspace", "demo-workspace", ".pmos-backups", ".git"}
        return [p for p in ROOT.rglob("*") if p.is_file() and not (set(p.relative_to(ROOT).parts) & skip)]


def cmd_check(a) -> None:
    files = [Path(f).resolve() for f in a.files] if a.files else committed_files()
    terms = []
    tp = ws_path("real") / "config" / "private-terms.txt"
    if tp.exists():
        terms = [t.strip() for t in tp.read_text(encoding="utf-8").splitlines() if t.strip() and not t.startswith("#")]
    problems = 0
    for p in files:
        if p.suffix.lower() not in TEXT_EXT:
            continue
        try:
            lines = p.read_text(encoding="utf-8").splitlines()
        except (UnicodeDecodeError, OSError):
            continue
        name = p.relative_to(ROOT) if p.is_relative_to(ROOT) else p
        for n, line in enumerate(lines, 1):
            found = []
            if "\u2014" in line:
                found.append("em dash")
            if "\u2013" in line:
                found.append("en dash")
            for label, rx in SECRET_PATTERNS:
                if rx.search(line):
                    found.append(label)
            for m in EMAIL.finditer(line):
                if not SAFE_EMAIL.search(m.group(0)):
                    found.append(f"email {m.group(0)}")
            if PHONE.search(line) and p.suffix != ".csv":
                found.append("phone number")
            low = line.lower()
            for t in terms:
                if t.lower() in low:
                    found.append("private term (from private-terms.txt)")
            for f in found:
                problems += 1
                say(f"{name}:{n}: {f}")
    if problems:
        say(f"\n{problems} problem(s). Fix them before you commit or share.")
        sys.exit(1)
    say(f"Checked {len(files)} files. No personal data, secrets, em dashes or en dashes found.")


def cmd_validate(a) -> None:
    errs = []
    for m in [x[1] for x in AREAS] + EXTRA_MODULES:
        p = SYSTEM / "modules" / m / "CONTEXT.md"
        if not p.exists():
            errs.append(f"missing {p.relative_to(ROOT)}")
            continue
        text = p.read_text(encoding="utf-8")
        for sec in ("## Inputs", "## Process", "## Audit", "## Outputs"):
            if sec not in text:
                errs.append(f"{p.relative_to(ROOT)}: no '{sec}' section")
        if len(text.splitlines()) > 80:
            errs.append(f"{p.relative_to(ROOT)}: more than 80 lines (ICM rule)")
    for t in TYPES:
        p = SYSTEM / "templates" / f"{t}.md"
        if not p.exists():
            errs.append(f"missing template {p.relative_to(ROOT)}")
        elif read_front_matter(p).get("type") != t:
            errs.append(f"{p.relative_to(ROOT)}: front matter type is not '{t}'")
    for k, c in load_registry(ws_path()).items():
        if c.get("tier") == 1:
            if not str(c.get("url", "")).startswith("https://"):
                errs.append(f"registry {k}: Tier 1 needs an https url")
            if not c.get("source"):
                errs.append(f"registry {k}: Tier 1 needs a source")
        elif c.get("tier") == 2 and not c.get("printing_press"):
            errs.append(f"registry {k}: Tier 2 needs printing_press")
    tomllib.loads((SYSTEM / "defaults" / "settings.toml").read_text(encoding="utf-8"))
    for e in errs:
        say(f"FAIL {e}")
    if errs:
        sys.exit(1)
    say("Tool files are valid: modules, templates, registry and default settings.")


# ---------------------------------------------------------------- main

def main(argv=None) -> None:
    ap = argparse.ArgumentParser(prog="pmos", description="PM OS helper. See AGENTS.md.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("mode"); p.add_argument("value", nargs="?", choices=["demo", "real"])
    sub.add_parser("init")
    p = sub.add_parser("demo"); p.add_argument("--keep", action="store_true", help="keep the current demo workspace")
    p = sub.add_parser("new"); p.add_argument("type"); p.add_argument("title")
    p = sub.add_parser("status"); p.add_argument("--json", action="store_true")
    sub.add_parser("map")
    p = sub.add_parser("anomalies"); p.add_argument("csv"); p.add_argument("--metric", required=True)
    p.add_argument("--date-col", default="date"); p.add_argument("--window", type=int, default=14); p.add_argument("--z", type=float, default=3.0)
    p = sub.add_parser("connect"); p.add_argument("--list", action="store_true"); p.add_argument("--agent", choices=["claude", "cursor", "codex", "other"])
    p.add_argument("--tools"); p.add_argument("--write", action="store_true"); p.add_argument("--allow-write-url", action="store_true"); p.add_argument("--record")
    p = sub.add_parser("approve"); p.add_argument("id")
    p = sub.add_parser("reject"); p.add_argument("id")
    p = sub.add_parser("update"); p.add_argument("--from", dest="source"); p.add_argument("--data-only", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    p = sub.add_parser("check"); p.add_argument("files", nargs="*")
    sub.add_parser("validate")
    sub.add_parser("version")
    a = ap.parse_args(argv)
    {
        "mode": cmd_mode, "init": cmd_init, "demo": cmd_demo, "new": cmd_new, "status": cmd_status, "map": cmd_map,
        "anomalies": cmd_anomalies, "connect": cmd_connect, "approve": lambda x: cmd_approve(x, "approved"),
        "reject": lambda x: cmd_approve(x, "rejected"), "update": cmd_update, "check": cmd_check,
        "validate": cmd_validate, "version": lambda x: say(f"PM OS {version()}"),
    }[a.cmd](a)


if __name__ == "__main__":
    main()
