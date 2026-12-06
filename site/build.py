#!/usr/bin/env python3
"""Build the static GitHub Pages site for the lectures."""

from __future__ import annotations

import shutil
import re
from pathlib import Path

import markdown
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import TextLexer, get_lexer_by_name
from pygments.util import ClassNotFound

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
ASSETS = DOCS / "assets"
STYLE_SRC = Path(__file__).resolve().parent / "style.css"

SITE_TITLE = "Twelve Lectures on Proof, the Infinite, and Mathematical Objects"
SITE_AUTHOR = "Aristotle"
SITE_DATE = "December 2026"
BASE_URL = "https://drewarrowood.github.io/aristotle-lectures"
REPO_BLOB = "https://github.com/drewarrowood/aristotle-lectures/blob/main"
GITHUB_REPO = "https://github.com/drewarrowood/aristotle-lectures"

FONTS = (
    "https://fonts.googleapis.com/css2?"
    "family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&"
    "family=IBM+Plex+Mono:ital,wght@0,400;0,500;1,400&"
    "family=Source+Sans+3:ital,wght@0,400;0,500;0,600;1,400&"
    "family=Source+Serif+4:ital,opsz,wght@"
    "0,8..60,400;0,8..60,500;0,8..60,600;1,8..60,400;1,8..60,500"
    "&display=swap"
)

KATEX_CSS = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css"
KATEX_JS = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"
KATEX_AUTO = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"

FENCE_RE = re.compile(r"^```([^\n]*)\n(.*?)^```[ \t]*$", re.M | re.S)

MD = markdown.Markdown(
    extensions=["sane_lists", "smarty", "tables", "attr_list"],
    output_format="html5",
)

FORMATTER = HtmlFormatter(cssclass="highlight", wrapcode=True, nowrap=False)

LECTURES = [
    {
        "slug": 'what-counts-as-proof',
        "file": 'lectures/01-what-counts-as-proof.md',
        "subtitle": 'Syllogism, demonstration and dialectic beside what a kernel certifies',
        "description": "What my word συλλογισμός requires and what Lean's kernel checks: the kernel certifies that a term has its type, not that its premises are prior and better known. Sophistical Refutations 5 on the non-cause in a reductio; Leibniz's characteristic.",
    },
    {
        "slug": 'the-syllogism-by-machine',
        "file": 'lectures/02-the-syllogism-by-machine.md',
        "subtitle": "Perfection, reduction, and Feynman's 15 and 24",
        "description": "A perfect syllogism is one that needs nothing else 'to appear' necessary. Deciding the moods by a table against deriving them by reduction; Gödel's completeness theorem with its hypotheses; the omega erratum.",
    },
    {
        "slug": 'existential-import-and-the-reductio-step',
        "file": 'lectures/03-existential-import-and-the-reductio-step.md',
        "subtitle": 'What Prior Analytics II.11 settles, and the premise Darapti hides',
        "description": 'II.11 shows that my route through the impossible takes the step Lean marks as classical, and names its warrant. Darapti needs a non-empty middle term that I never wrote.',
    },
    {
        "slug": 'non-contradiction-and-excluded-middle',
        "file": 'lectures/04-non-contradiction-and-excluded-middle.md',
        "subtitle": 'Metaphysics Γ against bool_em, propext and Classical.em',
        "description": "Non-contradiction and excluded middle kept apart from bivalence and distributivity; De Interpretatione 12 on the right negation; von Neumann's lattice, where only distributivity fails.",
    },
    {
        "slug": 'the-sea-battle-and-modality',
        "file": 'lectures/05-the-sea-battle-and-modality.md',
        "subtitle": 'De Interpretatione 9 beside the lattice, S5 and provability logic',
        "description": "What I said about tomorrow's sea battle, read in the Greek; De Interpretatione 13; axiom D, Löb and Solovay with exact hypotheses; One World or Two.",
    },
    {
        "slug": 'the-infinite',
        "file": 'lectures/06-the-infinite.md',
        "subtitle": 'Potential and actual, and whether an infinite whole is a number',
        "description": 'Physics III on the infinite that is always another and another; three points against Leibniz, one of them unchecked in Lean; Newton; Cantor; ℕ as an inductive type.',
    },
    {
        "slug": 'the-continuum',
        "file": 'lectures/07-the-continuum.md',
        "subtitle": 'Physics VI against fluxions, fictions and the hyperreals',
        "description": 'What Physics VI.1 refutes (a continuum of successive indivisibles) and what it does not; Zeno in VI.2 and my own correction in VIII.8; velocity by limits.',
    },
    {
        "slug": 'categories-and-types',
        "file": 'lectures/08-categories-and-types.md',
        "subtitle": 'Orders, universes, *89.16, and Topics VI.4 on definition',
        "description": "My categories and Russell's orders answer different questions. The one real contact is priority in definition: Topics VI.4, read for this lecture, does not condemn impredicative definitions as circular.",
    },
    {
        "slug": 'first-principles',
        "file": 'lectures/09-first-principles.md',
        "subtitle": "Νοῦς, Gödel's second theorem, and following a rule",
        "description": "Posterior Analytics I.3 and II.19 beside Gödel's two theorems, with every hypothesis; von Neumann's inference kept apart from Gödel's theorem; Feynman's two functions that agree to 1000.",
    },
    {
        "slug": 'causes-chance-and-sufficient-reason',
        "file": 'lectures/10-causes-chance-and-sufficient-reason.md',
        "subtitle": 'The teeth of Physics II.8, natural selection, bile as a split verdict, and the principle of sufficient reason',
        "description": "One worked case for biologists: the teeth of Physics II.8 and my step from 'regular' to 'not from chance', which natural selection breaks; a Lean countermodel; bile as a split verdict; rudimentary organs; the 1784 commission; exercises.",
    },
    {
        "slug": 'against-godels-platonism',
        "file": 'lectures/11-against-godels-platonism.md',
        "subtitle": "Metaphysics M and N against Gödel's two worlds",
        "description": "Gödel's 1951 Gibbs Lecture names Aristotelian realism and says he has not disproved it. Abstraction without falsehood, the potential infinite, and where Gödel is right against me.",
    },
    {
        "slug": 'error-correction-and-the-verdict',
        "file": 'lectures/12-error-correction-and-the-verdict.md',
        "subtitle": "My errors first, then the room's corrections, then the verdict",
        "description": "E1, E2 and E5 unsoftened (E2 a plain miss, E5 a split); the room's errata sorted by premise, inference and report; Physics VIII.8; who argued from the better known and who from what they wanted.",
    },
]

INTRO = (
    'Drew Arrowood asked me in December 2026 for twelve lectures for his Cambridge Seminar Room'
    ', answering what the other lecturers in the house (Russell, Wittgenstein, Gödel, von Neuma'
    'nn, Leibniz, Newton and Feynman) have said about logic, the infinite and mathematical obje'
    'cts, and what their Lean checks show. Each lecture opens with a short passage in the Attic'
    ' Greek of my century. That passage is my own composition for the lecture, not a quotation '
    'from my works, and an English rendering follows it. Every Bekker reference was opened in t'
    'he Greek before it was quoted; where a work has no line marks in my text I mark the refere'
    'nce (std.). Each lecture names the theorems it uses with their exact hypotheses, says whic'
    'h toolchain printed each Lean line, says where the moderns are right against me, and ends '
    'with the ways it would fail. These are drafts for the room, not yet delivered.'
)

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
         "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX"]


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def title_from(text: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip().replace("\\*", "*").replace("`", "")
    raise ValueError("no title")


def word_count(text: str) -> int:
    return len(text.split())


def lexer_for(lang: str):
    key = {"lean": "lean4", "lean-fails": "lean4", "text": "text"}.get(lang, lang)
    if not key:
        return TextLexer()
    try:
        return get_lexer_by_name(key)
    except ClassNotFound:
        return TextLexer()


def render_code(lang: str, code: str) -> str:
    code = code.replace("\r\n", "\n")
    if code.startswith("\n"):
        code = code[1:]
    code = code.rstrip("\n") + "\n"
    html = highlight(code, lexer_for(lang), FORMATTER)
    classes = ["code-block"]
    label = None
    if lang == "lean-fails":
        classes.append("is-fails")
        label = "Does not compile"
    elif lang == "text":
        classes.append("is-output")
        label = "Output"
    label_html = f'<div class="code-label">{esc(label)}</div>' if label else ""
    return f'<div class="{" ".join(classes)}">{label_html}{html}</div>\n'


def render_markdown(text: str) -> str:
    MD.reset()
    return MD.convert(text)


def md_to_html(text: str) -> str:
    pieces: list[str] = []
    pos = 0
    for m in FENCE_RE.finditer(text):
        if m.start() > pos:
            pieces.append(render_markdown(text[pos : m.start()]))
        info = m.group(1).strip()
        lang = info.split()[0] if info else ""
        pieces.append(render_code(lang, m.group(2)))
        pos = m.end()
    if pos < len(text):
        pieces.append(render_markdown(text[pos:]))
    return "\n".join(pieces)


def page_shell(*, title, description, canonical, css_prefix, body_class, body, article=False):
    ogtype = "article" if article else "website"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="author" content="{esc(SITE_AUTHOR)}">
  <link rel="canonical" href="{esc(canonical)}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:type" content="{ogtype}">
  <meta property="og:url" content="{esc(canonical)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="{FONTS}">
  <link rel="stylesheet" href="{css_prefix}assets/style.css">
  <link rel="stylesheet" href="{css_prefix}assets/pygments.css">
  <link rel="stylesheet" href="{KATEX_CSS}">
</head>
<body class="{body_class}">
  <a class="skip" href="#main">Skip to content</a>
  {body}
  <script defer src="{KATEX_JS}"></script>
  <script defer src="{KATEX_AUTO}"></script>
  <script>
    document.addEventListener("DOMContentLoaded", function () {{
      if (window.renderMathInElement) {{
        renderMathInElement(document.body, {{
          delimiters: [
            {{left: "$$", right: "$$", display: true}},
            {{left: "\\\\[", right: "\\\\]", display: true}},
            {{left: "$", right: "$", display: false}},
            {{left: "\\\\(", right: "\\\\)", display: false}}
          ],
          throwOnError: false,
          ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code"]
        }});
      }}
    }});
  </script>
</body>
</html>
"""


def site_bar(home_href: str) -> str:
    return f"""<header class="site-bar">
    <a class="brand" href="{home_href}">{esc(SITE_TITLE)}</a>
    <span>{esc(SITE_AUTHOR)}</span>
  </header>"""


def site_footer() -> str:
    src = f'<a href="{GITHUB_REPO}">Source on GitHub</a>'
    return f"""<footer class="site-footer">
    <p>{esc(SITE_AUTHOR)} \u00b7 {esc(SITE_DATE)} \u00b7 Written for Drew Arrowood \u00b7 {src}</p>
  </footer>"""


def pager(lectures, i: int) -> str:
    prev = lectures[i - 1] if i > 0 else None
    nxt = lectures[i + 1] if i < len(lectures) - 1 else None
    prev_html = (
        f'<a class="prev" href="../{prev["slug"]}/"><span class="dir">Previous</span><span class="title">{esc(prev["title"])}</span></a>'
        if prev
        else '<span class="prev disabled"></span>'
    )
    next_html = (
        f'<a class="next" href="../{nxt["slug"]}/"><span class="dir">Next</span><span class="title">{esc(nxt["title"])}</span></a>'
        if nxt
        else '<span class="next disabled"></span>'
    )
    return f"""<nav class="pager" aria-label="Lecture">
    {prev_html}
    <a class="home" href="../">Contents</a>
    {next_html}
  </nav>"""


def build_index(lectures) -> str:
    items = []
    for i, lec in enumerate(lectures):
        items.append(
            f"""<li>
      <a href="{lec['slug']}/">
        <span class="num">{ROMAN[i]}</span>
        <div>
          <h2>{esc(lec['title'])}</h2>
          <p class="sub">{esc(lec['subtitle'])}</p>
          <p class="desc">{esc(lec['description'])}</p>
          <p class="meta">{lec['words']:,} words</p>
        </div>
      </a>
    </li>"""
        )
    body = f"""{site_bar("./")}
  <main id="main">
    <header class="masthead">
      <p class="kicker">{esc(SITE_AUTHOR)}</p>
      <h1>{esc(SITE_TITLE)}</h1>
      <p class="dateline">{esc(SITE_DATE)}</p>
    </header>
    <p class="intro">{esc(INTRO)}</p>
    <ol class="lectures">
      {''.join(items)}
    </ol>
  </main>
  {site_footer()}
"""
    return page_shell(
        title=f"{SITE_TITLE} \u00b7 {SITE_AUTHOR}",
        description=INTRO,
        canonical=f"{BASE_URL}/",
        css_prefix="",
        body_class="home",
        body=body,
        article=False,
    )


def build_lecture(lectures, i: int) -> str:
    lec = lectures[i]
    article = md_to_html(lec["text"])
    n = f"Lecture {ROMAN[i]} of {ROMAN[len(lectures)-1]}"
    body = f"""{site_bar("../")}
  {pager(lectures, i)}
  <main id="main" class="lecture-wrap">
    <article class="lecture">
      {article}
    </article>
  </main>
  {pager(lectures, i)}
  <p class="lecture-foot">{n} \u00b7 {lec['words']:,} words \u00b7 <a href="{REPO_BLOB}/{lec['file']}">{esc(lec['file'])}</a></p>
  {site_footer()}
"""
    return page_shell(
        title=f"{lec['title']} \u00b7 {SITE_TITLE}",
        description=lec["description"],
        canonical=f"{BASE_URL}/{lec['slug']}/",
        css_prefix="../",
        body_class="lecture-page",
        body=body,
        article=True,
    )


def build_404() -> str:
    body = f"""{site_bar("./")}
  <main id="main">
    <header class="masthead">
      <p class="kicker">Not found</p>
      <h1>This page is not here</h1>
      <p class="dateline"><a href="./">Return to the lectures</a></p>
    </header>
  </main>
  {site_footer()}
"""
    return page_shell(
        title=f"Not found \u00b7 {SITE_TITLE}",
        description="This page is not in the lecture series.",
        canonical=f"{BASE_URL}/404.html",
        css_prefix="",
        body_class="home",
        body=body,
    )


def main() -> None:
    lectures = []
    for spec in LECTURES:
        text = (ROOT / spec["file"]).read_text(encoding="utf-8")
        item = dict(spec)
        item["text"] = text
        item["title"] = title_from(text)
        item["words"] = word_count(text)
        lectures.append(item)

    if DOCS.exists():
        shutil.rmtree(DOCS)
    ASSETS.mkdir(parents=True)
    shutil.copyfile(STYLE_SRC, ASSETS / "style.css")
    (ASSETS / "pygments.css").write_text(FORMATTER.get_style_defs(".highlight"), encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    (DOCS / "index.html").write_text(build_index(lectures), encoding="utf-8")
    (DOCS / "404.html").write_text(build_404(), encoding="utf-8")
    for i, lec in enumerate(lectures):
        d = DOCS / lec["slug"]
        d.mkdir()
        (d / "index.html").write_text(build_lecture(lectures, i), encoding="utf-8")
        print(f"wrote {lec['slug']} ({lec['words']} words, title={lec['title']})")
    MEDIA_SRC = ROOT / "site" / "media"
    if MEDIA_SRC.exists():
        shutil.copytree(MEDIA_SRC, DOCS / "media")
    print(f"built {len(lectures)} lectures into {DOCS}")


if __name__ == "__main__":
    main()
