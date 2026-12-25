"""Assemble frozen referee reports and one editorial assessment. Python 3.9+."""
import argparse
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from publish import publish

IMPACT = {
    "critical": ("核心论证尚未成立", "Central claim unresolved"),
    "major": ("建议实质性修订", "Substantive revision"),
    "local": ("建议局部修订", "Local revision"),
    "clear": ("无待处理问题", "No outstanding issues"),
    "unknown": ("整体判断待核", "Overall assessment pending"),
}
KIND = {
    "text": ("文字", "Text"), "figure": ("图表", "Display"),
    "analysis": ("分析", "Analysis"), "evidence": ("证据", "Evidence"),
    "confirm": ("作者确认", "Author input"), "retain": ("保留", "Retain"),
}
STATE = {
    "pending": ("待处理", "Open"), "drafted": ("已有草案", "Drafted"),
    "check": ("待确认", "To confirm"), "partial": ("部分解决", "Partial"),
    "verified": ("核实完成", "Verified"), "retained": ("有据保留", "Retained"),
    "deferred": ("暂缓", "Deferred"),
}
CHECK = {
    "checked": ("核对相符", "Checked"), "confirmed": ("确认问题", "Issue confirmed"),
    "uncertain": ("仍有歧义", "Uncertain"), "missing": ("材料不足", "Not verifiable"),
}
MODES = {
    "review": ("模拟同行评审", "Mock peer review"),
    "response": ("逐条回复草案", "Draft point-by-point response"),
    "recheck": ("修订稿复核", "Revision check"),
}
SETUPS = {
    "isolated": ("各视角在独立上下文中审读同一版本。", "Reviewers read the same version in isolated contexts."),
    "shared": ("各视角共用同一上下文。", "All perspectives shared one context."),
    "single": ("单视角审读。", "Single perspective."),
}


def require(cond, message):
    if not cond:
        raise ValueError(message)


def unique(pairs):
    obj = {}
    for key, value in pairs:
        require(key not in obj, f"Duplicate JSON key {key}")
        obj[key] = value
    return obj


def read(p):
    return json.loads(Path(p).read_text(encoding="utf-8-sig"), object_pairs_hook=unique)


def fields(d, *keys):
    require(isinstance(d, dict), "Expected a JSON object")
    for k in keys:
        require(isinstance(d.get(k), str) and d[k].strip(), f"Missing text {k} in {d.get('id', 'case')}")
        require(not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", d[k]), f"Invalid character in {k}")


def items(d, key, optional=False):
    result = d.get(key, [] if optional else None)
    require(isinstance(result, list), f"Expected array {key}")
    return result


def references(item, known):
    refs = items(item, "refs")
    require(refs and all(isinstance(x, str) and x in known for x in refs), f"Empty or unknown references {refs}")
    require(len(set(refs)) == len(refs), f"Duplicate reference in {refs}")
    return refs


def validate(d, revision=None):
    fields(d, "title", "language", "mode", "scope", "assessment", "impact")
    require(d["language"] in ("zh", "en") and d["mode"] in MODES, "Unknown language or mode")
    require(d["impact"] in IMPACT, "Unknown impact")
    if d["impact"] == "unknown" or "limits" in d:
        fields(d, "limits")
    if d["impact"] in ("critical", "major", "local") or "first" in d:
        fields(d, "first")
    for key in ("ruling", "letter"):
        if key in d:
            fields(d, key)
    known, required, blocking, reviewers = set(), set(), set(), set()
    reported = {}
    def register(obj, pattern, needs_action=True):
        fields(obj, "id")
        key = obj["id"]
        require(re.fullmatch(pattern, key) and key not in known, f"Invalid or repeated identifier {key}")
        known.add(key)
        if needs_action:
            required.add(key)
        return key

    if d["mode"] == "review":
        require(not d.get("comments") and not d.get("letter"), "Incoming letters belong in response mode")
        reports = items(d, "reviews")
        require(reports and d.get("setup") in SETUPS, "Specify reports and their actual setup")
        require((len(reports) == 1) == (d["setup"] == "single"), "Review count and setup disagree")
        for r in reports:
            fields(r, "id", "focus", "summary", "strength")
            if "limits" in r:
                fields(r, "limits")
            name = r["id"]
            require(re.fullmatch(r"R[1-9]\d*", name) and name not in reviewers, f"Invalid or repeated reviewer {name}")
            reviewers.add(name)
            for issue in items(r, "issues"):
                key = register(issue, name + r"-[Mm][1-9]\d*")
                fields(issue, "title", "where", "claim", "reason", "test")
                if "rewrite" in issue:
                    fields(issue, "rewrite")
                require(isinstance(issue.get("blocking"), bool), f"{key} requires boolean blocking")
                if issue["blocking"]:
                    require("-M" in key, f"Minor concern {key} cannot be blocking")
                    blocking.add(key)
                reported[key] = name
        for group in items(d, "consensus", True):
            fields(group, "finding")
            refs = references(group, reported)
            require(d["setup"] == "isolated" and len({reported[x] for x in refs}) >= 2,
                    "Consensus needs distinct independent reviewers")
        require(items(d, "audit"), "Include a separate check or a specific limitation")
    else:
        require(not d.get("reviews") and not d.get("consensus"), "Do not mix supplied comments with mock reviews")
        require(items(d, "comments"), "The actual comments are required")
        for comment in d["comments"]:
            register(comment, r"[A-Za-z0-9][A-Za-z0-9._-]{0,47}")
            fields(comment, "original", "reply", "where")

    for record in items(d, "audit", True):
        fields(record, "status", "where", "detail")
        require(record["status"] in CHECK, "Unknown audit status")
        register(record, r"A[1-9]\d*", record["status"] == "confirmed")
        for source in items(record, "sources", True):
            fields(source, "label", "url")
            url = urlsplit(source["url"])
            require(url.scheme == "https" and url.hostname and not url.username and not url.password
                    and not re.search(r"[\s<>\\]", source["url"]), "Use a public HTTPS source URL")

    outstanding = set()
    associated = set()
    for task in items(d, "tasks"):
        fields(task, "id", "priority", "kind", "status", "target", "action", "check")
        for key in ("replacement", "proof", "need"):
            if key in task:
                fields(task, key)
        tid = task["id"]
        require(re.fullmatch(r"T[1-9]\d*", tid) and tid not in known and tid not in associated, f"Bad task ID {tid}")
        associated.add(tid)
        refs = references(task, known)
        required.difference_update(refs)
        p, k, s = task["priority"], task["kind"], task["status"]
        require(p in ("P0", "P1", "P2") and k in KIND and s in STATE, f"Unknown classification for {tid}")
        if s == "verified":
            fields(task, "proof")
            require(revision and revision.is_file() and revision.stat().st_size,
                    "A verified task needs --revised and a location in proof")
        elif s == "retained":
            fields(task, "proof")
        else:
            if s in ("partial", "check", "deferred"):
                fields(task, "need")
            outstanding.add(p)
            if blocking.intersection(refs) and p != "P0":
                fields(task, "proof")
                require(d.get("ruling"), f"Explain any change to blocking status for {tid}")
    require(not required, f"No disposition for {sorted(required)}")
    if d["impact"] != "unknown":
        expected = ("critical" if "P0" in outstanding else "major" if "P1" in outstanding
                    else "local" if "P2" in outstanding else "clear")
        require(d["impact"] == expected, f"Reconcile open priorities with impact. Expected {expected}")


def build(d):
    blocks = []
    en = d["language"] == "en"
    def tr(zh, english):
        return english if en else zh
    def label(mapping, key):
        return mapping[key][int(en)]
    def add(kind, text, key=""):
        blocks.append((kind, text, key))
    def sep(seq):
        return (", " if en else "、").join(seq)
    def optional(obj, name, zh, eng, style="text"):
        if name in obj:
            add(style, obj[name], tr(zh, eng))

    mode = d["mode"]
    add("title", d["title"])
    add("lead", label(IMPACT, d["impact"]), label(MODES, mode))
    add("text", d["assessment"])
    optional(d, "first", "优先处理", "Priority")
    if d["tasks"]:
        counts = [label(KIND, k) + " " + str(sum(t["kind"] == k for t in d["tasks"]))
                  for k in KIND if any(t["kind"] == k for t in d["tasks"])]
        add("meta", sep(counts), tr("任务分类", "Work by type"))
    scope = d["scope"]
    if mode == "review":
        scope += " " + label(SETUPS, d["setup"])
    add("meta", scope, tr("审读范围", "Scope"))
    # Preserve the submitted reports. Group identical scope notes only for display.
    scope_notes = {d["scope"].strip()}
    if "limits" in d and d["limits"].strip() not in scope_notes:
        add("meta", d["limits"], tr("核查说明", "Scope note"))
        scope_notes.add(d["limits"].strip())
    if mode == "review":
        notes = {}
        for r in d["reviews"]:
            note = r.get("limits", "").strip()
            if note and note not in scope_notes:
                notes.setdefault(note, []).append(r["id"])
        for note, ids in notes.items():
            if len(ids) > 1:
                add("meta", note, sep(ids) + tr(" 核查说明", " scope note"))
                scope_notes.add(note)
    if d.get("consensus"):
        add("h2", tr("独立评审的共同发现", "Independent agreement"))
        for grp in d["consensus"]:
            add("text", grp["finding"], sep(grp["refs"]))
    optional(d, "ruling", "意见取舍", "Editorial assessment")
    if d.get("letter"):
        add("h2", tr("致编辑", "Letter to the editor"))
        add("text", d["letter"])

    if mode == "review":
        for r in d["reviews"]:
            add("section", r["id"] + "   " + r["focus"])
            add("text", r["summary"])
            add("text", r["strength"], tr("值得保留", "Strength"))
            if "limits" in r and r["limits"].strip() not in scope_notes:
                add("meta", r["limits"], tr("核查说明", "Scope note"))
            for marker, caption in [("-M", tr("主要问题", "Major concerns")), ("-m", tr("次要问题", "Minor comments"))]:
                found = [i for i in r["issues"] if marker in i["id"]]
                if not found:
                    continue
                add("h2", caption)
                for i in found:
                    suffix = tr("（影响核心论证）", " (blocking)") if i["blocking"] else ""
                    add("h3", i["id"] + "   " + i["title"] + suffix)
                    add("anchor", i["where"])
                    add("text", i["claim"], tr("稿件表述", "Claim"))
                    add("text", i["reason"])
                    add("text", i["test"], tr("修改与核对", "Resolution"))
                    optional(i, "rewrite", "改写建议", "Suggested text", "quote")
    else:
        add("section", tr("逐条回复", "Point-by-point response") if mode == "response" else tr("逐条复核", "Itemized checks"))
        for i in d["comments"]:
            add("h3", i["id"] + "   " + i["original"])
            add("text", i["reply"], tr("拟回复", "Draft reply") if mode == "response" else tr("复核结论", "Finding"))
            add("meta", i["where"], tr("依据", "Evidence"))

    if d.get("audit"):
        add("flow", tr("编辑核查", "Editorial verification"))
        for a in d["audit"]:
            add("check", a["id"] + "   " + label(CHECK, a["status"]) + "   " + a["where"])
            add("detail", a["detail"])
            if a.get("sources"):
                add("links", a["sources"])

    tasks = sorted(d["tasks"], key=lambda t: t["priority"])
    if tasks:
        add("section" if len(tasks) > 4 else "h2", tr("修订清单", "Revision plan"))
        add("meta", tr("P0 涉及核心论证，P1 影响主要解释，P2 为局部完善。状态列记录实际进度。",
                       "P0 affects the central claim, P1 affects interpretation, P2 is a local edit. Status reflects actual progress."))
        rows = [tr(["任务与来源", "位置与动作", "验收条件", "处理状态"],
                   ["ID and origin", "Action and location", "Acceptance check", "Work and status"])]
        for t in tasks:
            rows.append([t["id"] + "   " + t["priority"] + "\n" + sep(t["refs"]),
                         t["target"] + "\n" + t["action"], t["check"],
                         label(KIND, t["kind"]) + "\n" + label(STATE, t["status"])])
        add("table", rows)
        extras = [t for t in tasks if any(k in t for k in ("replacement", "proof", "need"))]
        if len(extras) >= 6:
            add("section", tr("建议文字与处置依据", "Suggested wording and supporting evidence"))
        for t in tasks:
            if not any(k in t for k in ("replacement", "proof", "need")):
                continue
            add("h3", t["id"] + "   " + t["target"])
            optional(t, "replacement", "建议采用", "Suggested text", "quote")
            optional(t, "proof", "核对依据", "Basis")
            optional(t, "need", "尚需", "Pending")
    return blocks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=Path)
    parser.add_argument("--review", action="append", type=Path, default=[])
    parser.add_argument("--revised", type=Path)
    parser.add_argument("--out", type=Path, help="A new .docx path. Writes a matching .md as well.")
    parser.add_argument("--check", action="store_true", help="Validate only, without Word dependencies")
    parser.add_argument("--md-only", action="store_true", help="Write only Markdown with an .md output path")
    args = parser.parse_args()
    try:
        d = read(args.case)
        if args.review:
            require("reviews" not in d, "Use either --review or inline reviews, not both")
            d["reviews"] = [read(p) for p in args.review]
        validate(d, args.revised)
        blocks = build(d)
        if args.check:
            print(f"Valid. {len(blocks)} content blocks, {len(d['tasks'])} tasks.")
            return
        require(args.out, "Specify --out or --check")
        publish(blocks, args.out, args.md_only, d["language"], MODES[d["mode"]][int(d["language"] == "en")])
    except (ValueError, TypeError, KeyError, OSError, ImportError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
