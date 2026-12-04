#!/usr/bin/env python3
"""Build the time-complexity course (Thai) into ../ as static HTML.

    cd complexity/src && npm i && python3 build.py

Sources are md/<slug>.md. Besides ordinary Markdown they may use:

    $x$ , $$x$$          math, rendered to HTML by KaTeX at build time (no JS on the page)
    :::def  title        boxed blocks: def (นิยาม), thm (ทฤษฎีบท), proof (พิสูจน์),
    :::thm  title        note, tip, warn, exam (ออกสอบบ่อย), ex (ตัวอย่าง)
    ...
    :::
    :::q 2 title         a practice problem, difficulty 1-3 stars, numbered automatically
    question ...
    :::sol
    solution ...         hidden behind "ดูเฉลย"
    :::

Every formula goes through KaTeX with throwOnError, so a broken formula stops the build.
"""
import html
import json
import os
import re
import shutil
import subprocess
import sys

import markdown
from markdown.extensions.toc import slugify_unicode

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)  # complexity/

# (slug, chapter label, Thai title, one-line description)
CHAPTERS = [
    ("index", "", "หน้าแรก", "เริ่มที่นี่: ภาพรวมคอร์ส วิธีอ่าน และกลยุทธ์ทำข้อสอบ"),
    ("01-basics", "01", "พื้นฐานการวิเคราะห์อัลกอริทึม", "นับจำนวนขั้นตอน, best / worst / average case, อัตราการเติบโต"),
    ("02-notation", "02", "สัญกรณ์เชิงเส้นกำกับ O, Ω, Θ, o, ω", "นิยาม, พิสูจน์ด้วย c และ n₀, ใช้ลิมิต, เรียงลำดับฟังก์ชัน"),
    ("03-math", "03", "เครื่องมือคณิตศาสตร์", "log, เลขยกกำลัง, ผลรวมอนุกรม, harmonic, Stirling, ประมาณด้วยอินทิกรัล"),
    ("04-loops", "04", "วิเคราะห์โค้ดแบบวนลูป", "ลูปซ้อน, ลูปที่ขึ้นกับตัวแปรนอก, ลูป log, ลูป harmonic, while"),
    ("05-recurrences", "05", "โค้ดเรียกซ้ำและการแก้ recurrence (I)", "เขียน recurrence จากโค้ด, วิธีแทนค่าซ้ำ, วิธีเดาแล้วพิสูจน์ (substitution)"),
    ("06-master", "06", "Recursion tree และ Master theorem (II)", "ต้นไม้การเรียกซ้ำ, Master theorem 3 กรณี, เปลี่ยนตัวแปร, recurrence เชิงเส้น"),
    ("07-amortized", "07", "การวิเคราะห์แบบ amortized", "aggregate, accounting, potential: dynamic array, binary counter, multipop"),
    ("08-data-structures", "08", "ความซับซ้อนของโครงสร้างข้อมูล", "array, list, stack/queue, heap, BST, AVL, hash, union-find, กราฟ"),
    ("09-sorting", "09", "การเรียงลำดับ การค้นหา และขอบเขตล่าง", "sort ทุกแบบ, quicksort เฉลี่ย, decision tree Ω(n log n), selection"),
    ("10-algorithms", "10", "อัลกอริทึมกราฟ, DP, greedy และ P / NP", "BFS/DFS, Dijkstra, Bellman-Ford, Floyd, MST, DP, pseudo-polynomial, NP"),
    ("11-exam", "11", "ชุดข้อสอบรวม (จำลองสนามจริง)", "ข้อสอบผสมทุกหัวข้อ พร้อมเฉลยละเอียด"),
    ("summary", "★", "สรุปก่อนสอบ", "หน้าเดียวจบ: สูตร ตาราง และวิธีคิด สำหรับทบทวนนาทีสุดท้าย"),
]

BOX_LABEL = {
    "def": "นิยาม", "thm": "ทฤษฎีบท", "proof": "พิสูจน์", "note": "หมายเหตุ",
    "tip": "เคล็ดลับ", "warn": "ระวัง", "exam": "ออกสอบบ่อย", "ex": "ตัวอย่าง",
}
STARS = {1: "★☆☆", 2: "★★☆", 3: "★★★"}
LEVEL = {1: "ง่าย", 2: "กลาง", 3: "ยาก"}

MD_EXT = ["tables", "fenced_code", "codehilite", "attr_list", "sane_lists", "md_in_html", "toc"]
MD_CFG = {
    "codehilite": {"guess_lang": False, "css_class": "hl"},
    "toc": {"slugify": slugify_unicode, "permalink": False, "toc_depth": "2-3"},
}

problems = 0
math_items = []  # every formula of the whole site, rendered in one KaTeX run


def stash_math(text, where):
    """Replace $..$ / $$..$$ outside code with @@Mn@@ markers."""
    parts = re.split(r"(```.*?```|`[^`\n]+`)", text, flags=re.S)
    for i in range(0, len(parts), 2):
        def disp(m):
            math_items.append({"tex": m.group(1).strip(), "display": True, "where": where})
            return "\n\n@@M%d@@\n\n" % (len(math_items) - 1)

        def inl(m):
            math_items.append({"tex": m.group(1), "display": False, "where": where})
            return "@@M%d@@" % (len(math_items) - 1)

        p = re.sub(r"\$\$(.+?)\$\$", disp, parts[i], flags=re.S)
        p = re.sub(r"(?<![\\$])\$([^$\n]+?)\$", inl, p)
        parts[i] = p
    return "".join(parts)


def list_gaps(text):
    """Python-Markdown needs a blank line before a list; the sources often omit it."""
    out, fence, prev = [], False, ""
    for line in text.split("\n"):
        if line.startswith("```"):
            fence = not fence
        is_item = re.match(r"^(\s*)([-*]|\d+\.)\s", line)
        prev_item = re.match(r"^(\s*)([-*]|\d+\.)\s", prev) or prev.startswith("  ")
        if not fence and is_item and prev.strip() and not prev_item and not prev.startswith("|"):
            out.append("")
        out.append(line)
        prev = line
    return "\n".join(out)


def md_html(text):
    return markdown.markdown(text, extensions=MD_EXT, extension_configs=MD_CFG)


def blocks(text, chap):
    """Turn ::: blocks into raw HTML, kept aside under @@Bn@@ markers."""
    global problems
    store = []
    lines = text.split("\n")
    out, i, qnum = [], 0, 0
    while i < len(lines):
        m = re.match(r"^:::(\w+)\s*(.*)$", lines[i])
        if not m or m.group(1) in ("sol",):
            out.append(lines[i])
            i += 1
            continue
        kind, arg = m.group(1), m.group(2).strip()
        body, sol, cur = [], None, None
        cur = body
        i += 1
        while i < len(lines) and lines[i].strip() != ":::":
            if lines[i].strip() == ":::sol":
                sol = []
                cur = sol
            else:
                cur.append(lines[i])
            i += 1
        if i >= len(lines):
            sys.exit("unclosed :::%s in %s" % (kind, chap))
        i += 1
        inner = md_html("\n".join(body))
        if kind == "q":
            qnum += 1
            problems += 1
            mm = re.match(r"([123])\s*(.*)", arg)
            if not mm:
                sys.exit("':::q' needs a difficulty 1-3 in %s: %s" % (chap, arg))
            lv, title = int(mm.group(1)), mm.group(2)
            label = ("%s.%d" % (chap, qnum)) if chap.isdigit() else str(qnum)
            qid = "q-%s" % label.replace(".", "-")
            if sol is None:
                sys.exit("problem %s in %s has no :::sol" % (label, chap))
            h = ('<div class="q lv%d" id="%s"><div class="qh"><span class="qn">ข้อ %s</span>'
                 '<span class="lv" title="%s">%s</span><span class="qt">%s</span>'
                 '<label class="done" title="ทำแล้ว"><input type="checkbox" data-done="%s"> ทำแล้ว</label></div>'
                 '<div class="qb">%s</div><details class="sol"><summary>ดูเฉลย</summary><div class="sb">%s</div></details></div>'
                 ) % (lv, qid, label, LEVEL[lv], STARS[lv], md_inline(title), qid, inner, md_html("\n".join(sol)))
        elif kind in BOX_LABEL:
            title = BOX_LABEL[kind] + ((" · " + md_inline(arg)) if arg else "")
            if kind == "proof":
                h = '<details class="box proof" open><summary>%s</summary>%s<div class="qed">∎</div></details>' % (title, inner)
            else:
                h = '<div class="box %s"><div class="bt">%s</div>%s</div>' % (kind, title, inner)
        else:
            sys.exit("unknown block :::%s in %s" % (kind, chap))
        store.append(h)
        out.append("\n<div>@@B%d@@</div>\n" % (len(store) - 1))
    return "\n".join(out), store


def md_inline(s):
    h = md_html(s)
    return re.sub(r"^<p>(.*)</p>$", r"\1", h.strip(), flags=re.S)


def chapter_sidebar(cur_slug, toc_tokens):
    items = []
    for slug, num, title, _ in CHAPTERS:
        on = " on" if slug == cur_slug else ""
        n = '<span class="cn">%s</span>' % num if num else '<span class="cn">⌂</span>'
        items.append('<li><a class="ch%s" href="%s.html">%s<span>%s</span></a>' % (on, slug, n, title))
        if slug == cur_slug and toc_tokens:
            sub = "".join('<li><a href="#%s">%s</a></li>' % (t["id"], t["name"])
                          for t in toc_tokens)
            items.append('<ul class="toc">%s</ul>' % sub)
        items.append("</li>")
    return '<ul class="chs">%s</ul>' % "".join(items)


def render_page(slug, num, title, body_html, toc_tokens, idx):
    prev_link = next_link = ""
    if idx > 0:
        p = CHAPTERS[idx - 1]
        prev_link = '<a class="pn prev" href="%s.html"><small>← ก่อนหน้า</small>%s</a>' % (p[0], p[2])
    if idx < len(CHAPTERS) - 1:
        n = CHAPTERS[idx + 1]
        next_link = '<a class="pn next" href="%s.html"><small>ถัดไป →</small>%s</a>' % (n[0], n[2])
    tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
    page_title = ("บทที่ %s · %s" % (num, title)) if num.isdigit() else title
    return (tpl.replace("{{TITLE}}", html.escape(page_title))
               .replace("{{SIDEBAR}}", chapter_sidebar(slug, toc_tokens))
               .replace("{{BODY}}", body_html)
               .replace("{{PAGECLASS}}", "pg-" + slug)
               .replace("{{PREVNEXT}}", prev_link + next_link))


def main():
    pages = []
    for idx, (slug, num, title, desc) in enumerate(CHAPTERS):
        src = open(os.path.join(HERE, "md", slug + ".md"), encoding="utf-8").read()
        src = src.replace("{{CHAPTER_CARDS}}", chapter_cards())
        src = re.sub(r"```diagram\n(.*?)\n```", lambda m: '\n\n<pre class="diagram">%s</pre>\n\n' % html.escape(m.group(1)), src, flags=re.S)
        src = list_gaps(src)
        src = stash_math(src, slug)
        src, store = blocks(src, num if num.isdigit() else slug)
        md = markdown.Markdown(extensions=MD_EXT, extension_configs=MD_CFG)
        body = md.convert(src)
        for k, h in enumerate(store):
            body = body.replace("<div>@@B%d@@</div>" % k, h)
        toc = [{"id": t["id"], "name": t["name"]} for t in md.toc_tokens]  # h2 level
        pages.append((idx, slug, num, title, body, toc))

    # one KaTeX run for every formula
    res = subprocess.run(["node", os.path.join(HERE, "katex_render.js")], input=json.dumps(math_items),
                         capture_output=True, text=True, cwd=HERE)
    if res.returncode != 0:
        sys.stderr.write(res.stderr)
        sys.exit("KaTeX failed")
    rendered = json.loads(res.stdout)

    def put_math(h):
        h = re.sub(r"<p>@@M(\d+)@@</p>", lambda m: rendered[int(m.group(1))], h)
        return re.sub(r"@@M(\d+)@@", lambda m: rendered[int(m.group(1))], h)

    for idx, slug, num, title, body, toc in pages:
        toc = [{"id": t["id"], "name": put_math(t["name"])} for t in toc]
        page = render_page(slug, num, title, put_math(body), toc, idx)
        if "@@M" in page or "@@B" in page or ":::" in page:
            sys.exit("leftover marker in " + slug)
        with open(os.path.join(OUT, slug + ".html"), "w", encoding="utf-8") as f:
            f.write(page)

    # assets: our css/js/fonts + KaTeX css and its woff2 fonts
    adir = os.path.join(OUT, "assets")
    os.makedirs(os.path.join(adir, "fonts"), exist_ok=True)
    for name in ("site.css", "site.js"):
        shutil.copy(os.path.join(HERE, "assets", name), adir)
    from pygments.formatters import HtmlFormatter
    with open(os.path.join(adir, "site.css"), "a", encoding="utf-8") as f:
        f.write("\n/* code colours (pygments, generated) */\n" + HtmlFormatter(style="monokai").get_style_defs(".hl"))
    for f in os.listdir(os.path.join(HERE, "assets", "fonts")):
        shutil.copy(os.path.join(HERE, "assets", "fonts", f), os.path.join(adir, "fonts"))
    kdir = os.path.join(HERE, "node_modules", "katex", "dist")
    css = open(os.path.join(kdir, "katex.min.css"), encoding="utf-8").read()
    # keep only woff2 sources: smaller repo, every current browser reads woff2
    css = re.sub(r",url\(fonts/[^)]+\.woff\) format\(\"woff\"\)", "", css)
    css = re.sub(r",url\(fonts/[^)]+\.ttf\) format\(\"truetype\"\)", "", css)
    css = css.replace("url(fonts/", "url(katex-fonts/")
    open(os.path.join(adir, "katex.min.css"), "w", encoding="utf-8").write(css)
    os.makedirs(os.path.join(adir, "katex-fonts"), exist_ok=True)
    for f in os.listdir(os.path.join(kdir, "fonts")):
        if f.endswith(".woff2"):
            shutil.copy(os.path.join(kdir, "fonts", f), os.path.join(adir, "katex-fonts"))
    print("built %d pages, %d formulas, %d practice problems" % (len(pages), len(math_items), problems))


def chapter_cards():
    cards = []
    for slug, num, title, desc in CHAPTERS[1:]:
        cards.append('<a class="card" href="%s.html"><span class="cn">%s</span><b>%s</b><small>%s</small></a>'
                     % (slug, num, title, desc))
    return '<div class="cards">%s</div>' % "".join(cards)


if __name__ == "__main__":
    main()
