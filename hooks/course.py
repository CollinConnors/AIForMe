"""AI For Me course hook (MkDocs).

Numbers and cross-links the course content at build time so nothing has to be
renumbered by hand:

* Homework questions on chapter pages are numbered globally in chapter order
  (Chapter 0 holds Questions 1-8, Chapter 1 continues at 9, and so on).
* Class activities are numbered per chapter (Activity 3.1, 3.2, ...).
* References on episode pages are labeled chapter.episode.reference (2.2.3).
* Each episode page gets a list of the homework questions tied to it.
* Each chapter page gets a table of its episodes.
* A "homework.md" page listing every question is generated.

Authoring syntax is described in README.md ("Adding content").
"""
import logging
import posixpath
import re

import yaml
from mkdocs.structure.files import File

log = logging.getLogger("mkdocs.hooks.course")

HW_TYPES = {
    "experiment": "Experiment",
    "opinion": "Opinion",
    "research": "Research",
    "calculation / analysis": "Calculation / Analysis",
    "calculation": "Calculation / Analysis",
    "analysis": "Calculation / Analysis",
}

BLOCK_RE = re.compile(r'^(\?\?\?\+?|!!!)\s+(homework|activity)\s+"(.*)"\s*$')
REFBLOCK_RE = re.compile(r'^(\?\?\?\+?|!!!)\s+references\b')
CITE_RE = re.compile(r"\[@(\d+)(?:\.(\d+)\.(\d+))?\]")
FM_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)

# Filled in by on_files
EPISODES = {}      # "3.4" -> {"src", "title", "chapter"}
CHAPTERS = {}      # 3 -> {"src", "title"}
QUESTIONS = []     # dicts in global order
REF_COUNT = {}     # "3.4" -> number of references


def _ep_key(ep):
    return tuple(int(x) for x in ep.split("."))


def _front_matter(text):
    m = FM_RE.match(text)
    return (yaml.safe_load(m.group(1)) or {}) if m else {}


def _rel(from_src, to_src, anchor=""):
    rel = posixpath.relpath(to_src, posixpath.dirname(from_src) or ".")
    return rel + (f"#{anchor}" if anchor else "")


def _blocks(lines, kind_filter):
    """Yield (start, end, kind, title, meta, body_start) for homework/activity blocks."""
    i = 0
    while i < len(lines):
        m = BLOCK_RE.match(lines[i])
        if not m or m.group(2) not in kind_filter:
            i += 1
            continue
        start, kind, title = i, m.group(2), m.group(3)
        j = i + 1
        meta = {}
        while j < len(lines):
            mm = re.match(r"^\s+(episode|episodes|type)\s*:\s*(.+?)\s*$", lines[j])
            if not mm:
                break
            meta[mm.group(1).rstrip("s")] = mm.group(2)
            j += 1
        body_start = j
        k = j
        while k < len(lines) and (not lines[k].strip() or lines[k].startswith((" ", "\t"))):
            k += 1
        yield start, k, kind, title, meta, body_start
        i = k


def _episodes_of(meta):
    raw = meta.get("episode", "")
    return [e.strip() for e in re.split(r"[,\s]+", raw) if e.strip()]


def on_files(files, config):
    EPISODES.clear(); CHAPTERS.clear(); QUESTIONS.clear(); REF_COUNT.clear()
    chapter_hw = {}
    for f in files.documentation_pages():
        text = f.content_string
        fm = _front_matter(text)
        if "episode" in fm:
            if not isinstance(fm["episode"], str):
                log.warning("%s: put the episode number in quotes (episode: \"%s\") so 3.10 is not read as 3.1",
                            f.src_uri, fm["episode"])
            ep = str(fm["episode"])
            EPISODES[ep] = {"src": f.src_uri, "title": fm.get("title", ""), "chapter": int(ep.split(".")[0])}
            lines = text.splitlines()
            count, inside = 0, False
            for line in lines:
                if REFBLOCK_RE.match(line):
                    inside = True
                    continue
                if inside and line.strip() and not line.startswith((" ", "\t")):
                    inside = False
                if inside and re.match(r"^\s+[-*]\s+", line):
                    count += 1
            REF_COUNT[ep] = count
        elif "chapter" in fm:
            num = int(fm["chapter"])
            CHAPTERS[num] = {"src": f.src_uri, "title": fm.get("title", "")}
            hw = []
            for _s, _e, _k, title, meta, _b in _blocks(text.splitlines(), {"homework"}):
                hw.append({"title": title, "episodes": _episodes_of(meta),
                           "type": meta.get("type", ""), "chapter": num, "src": f.src_uri})
            chapter_hw[num] = hw
    n = 0
    for num in sorted(chapter_hw):
        for q in chapter_hw[num]:
            n += 1
            q["num"] = n
            QUESTIONS.append(q)
    for q in QUESTIONS:
        for ep in q["episodes"]:
            if ep not in EPISODES:
                log.warning("Question %s (%s) is tied to episode %s, which has no page", q["num"], q["title"], ep)
            elif EPISODES[ep]["chapter"] != q["chapter"]:
                log.warning("Question %s is on Chapter %s but tied to episode %s", q["num"], q["chapter"], ep)
        if q["type"].lower() not in HW_TYPES:
            log.warning("Question %s (%s) has unknown type '%s'", q["num"], q["title"], q["type"])

    files.append(File.generated(config, "homework.md", content=_homework_index()))
    return files


def _type_badge(t):
    label = HW_TYPES.get(t.lower(), t or "Untyped")
    cls = label.split(" ")[0].lower()
    return f'<span class="hw-tag hw-type-{cls}">{label}</span>'


def _homework_index():
    out = ["---", "title: All Homework", "---", "", "# All Homework", "",
           "Every homework question in the course, numbered in chapter order. "
           "Select a question to open it on its chapter page.", "",
           "| # | Question | Chapter | Episode | Type |", "|---|---|---|---|---|"]
    for q in QUESTIONS:
        link = _rel("homework.md", q["src"], f"q{q['num']}")
        ch = CHAPTERS[q["chapter"]]
        chlink = _rel("homework.md", ch["src"])
        eps = ", ".join(f"[{e}]({_rel('homework.md', EPISODES[e]['src'])})" if e in EPISODES else e
                        for e in q["episodes"])
        out.append(f"| {q['num']} | [{q['title']}]({link}) | [{q['chapter']}. {ch['title']}]({chlink}) "
                   f"| {eps} | {_type_badge(q['type'])} |")
    if not QUESTIONS:
        out.append("| | No homework yet | | | |")
    return "\n".join(out) + "\n"


def _cite(markdown, page_src, page_ep):
    def repl(m):
        if m.group(2):
            ep, n = f"{m.group(1)}.{m.group(2)}", m.group(3)
        else:
            ep, n = page_ep, m.group(1)
        if not ep or ep not in EPISODES:
            log.warning("%s: citation [@%s] points to an unknown episode", page_src, m.group(0)[2:-1])
            return m.group(0)
        anchor = f"ref-{ep.replace('.', '-')}-{n}"
        target = "" if EPISODES[ep]["src"] == page_src else _rel(page_src, EPISODES[ep]["src"])
        return f"[[{ep}.{n}]]({target}#{anchor})"
    return CITE_RE.sub(repl, markdown)


def _chapter_page(markdown, page):
    num = int(page.meta["chapter"])
    src = page.file.src_uri
    lines = markdown.split("\n")
    qnums = iter(q["num"] for q in QUESTIONS if q["chapter"] == num)
    act = 0
    out, last = [], 0
    for start, end, kind, title, meta, body_start in _blocks(lines, {"homework", "activity"}):
        out.extend(lines[last:start])
        eps = _episodes_of(meta)
        tags = " ".join(f"[Episode {e}]({_rel(src, EPISODES[e]['src'])}){{ .hw-tag }}" if e in EPISODES
                        else f'<span class="hw-tag">Episode {e}</span>' for e in eps)
        safe = title.replace('"', "&quot;")
        if kind == "homework":
            q = next(qnums)
            out.append(f'<a id="q{q}"></a>')
            out.append(f'??? homework "Question {q}: {safe}"')
            out.append(f"    {tags} {_type_badge(meta.get('type', ''))}")
        else:
            act += 1
            out.append(f'<a id="activity-{num}-{act}"></a>')
            out.append(f'??? activity "Activity {num}.{act}: {safe}"')
            if tags:
                out.append(f"    {tags}")
        out.append("")
        out.extend(lines[body_start:end])
        last = end
    out.extend(lines[last:])
    md = "\n".join(out)

    rows = ["| Episode | Title | References | Homework |", "|---|---|---|---|"]
    eps = sorted((e for e in EPISODES if EPISODES[e]["chapter"] == num), key=_ep_key)
    for e in eps:
        qs = [q for q in QUESTIONS if e in q["episodes"]]
        ql = ", ".join(f"[Q{q['num']}](#q{q['num']})" for q in qs) or "—"
        rows.append(f"| {e} | [{EPISODES[e]['title']}]({_rel(src, EPISODES[e]['src'])}) "
                    f"| {REF_COUNT.get(e, 0) or '—'} | {ql} |")
    table = "\n".join(rows) if eps else "*Episodes for this chapter have not been planned yet.*"
    return md.replace("<!-- episode-list -->", table)


def _episode_page(markdown, page):
    ep = str(page.meta["episode"])
    src = page.file.src_uri
    lines = markdown.split("\n")
    out, inside, n = [], False, 0
    for line in lines:
        if REFBLOCK_RE.match(line):
            inside = True
            out.append(line)
            continue
        if inside and line.strip() and not line.startswith((" ", "\t")):
            inside = False
        m = re.match(r"^(\s+)[-*]\s+(.*)$", line) if inside else None
        if m:
            n += 1
            anchor = f"ref-{ep.replace('.', '-')}-{n}"
            out.append(f'{m.group(1)}- <span class="ref-label" id="{anchor}">[{ep}.{n}]</span> {m.group(2)}')
        else:
            out.append(line)
    md = "\n".join(out)

    qs = [q for q in QUESTIONS if ep in q["episodes"]]
    if qs:
        items = ["## Homework for This Episode", ""]
        for q in qs:
            items.append(f"- [Question {q['num']}: {q['title']}]({_rel(src, q['src'], 'q' + str(q['num']))}) "
                         f"{_type_badge(q['type'])}")
        block = "\n".join(items)
    else:
        block = ""
    if "<!-- episode-homework -->" in md:
        md = md.replace("<!-- episode-homework -->", block)
    elif block:
        md += "\n\n" + block + "\n"
    return md


CHLIST_RE = re.compile(r"^([ \t]*)<!-- chapter-(links|cards): (\d+)-(\d+) -->[ \t]*$", re.M)


def _chapter_lists(markdown, src):
    """Replace <!-- chapter-links: 0-2 --> / <!-- chapter-cards: 0-2 --> with chapter lists."""
    def repl(m):
        pad, style, lo, hi = m.group(1), m.group(2), int(m.group(3)), int(m.group(4))
        out = []
        for num in sorted(n for n in CHAPTERS if lo <= n <= hi):
            ch = CHAPTERS[num]
            link = _rel(src, ch["src"])
            eps = [e for e in EPISODES if EPISODES[e]["chapter"] == num]
            hw = sum(1 for q in QUESTIONS if q["chapter"] == num)
            if style == "links":
                note = "" if eps else ' <span class="ch-planned">planned</span>'
                out.append(f"{pad}- [{num}. {ch['title']}]({link}){note}")
            else:
                detail = (f"{len(eps)} episode{'s' if len(eps) != 1 else ''}" + (f" · {hw} homework" if hw else "")) if eps else "Planned"
                out += [f"{pad}-   **[{num}. {ch['title']}]({link})**", "",
                        f"{pad}    <span class=\"ch-detail\">{detail}</span>", ""]
        return "\n".join(out)
    return CHLIST_RE.sub(repl, markdown)


def on_page_markdown(markdown, page, config, files):
    markdown = _chapter_lists(markdown, page.file.src_uri)
    meta = page.meta or {}
    if "chapter" in meta:
        markdown = _chapter_page(markdown, page)
    elif "episode" in meta:
        markdown = _episode_page(markdown, page)
    ep = str(meta["episode"]) if "episode" in meta else None
    return _cite(markdown, page.file.src_uri, ep)
