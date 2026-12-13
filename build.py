#!/usr/bin/env python3
r"""Generate the arc.spin.systems/exp pages from the post sources in this repo.

    python3 build.py [--out DIR]

Reads every post at YYYY/MM/<slug>.md (and, when there is one, its KaTeX twin
YYYY/MM/<slug>.katex.md, which the page is then built from, with the Unicode text beside it for
the KaTeX toggle) and writes, under DIR
(default _site):

    exp/index.html                      the post index
    exp/YYYY/MM/<slug>/index.html       one page per post

Publishing copies DIR/exp/ to site/exp/ on arc's www branch (live on push) and to
static/exp/ on its master branch (kept by quill's rebuilds). See AGENTS.md.

The output is a pure function of the sources: no timestamps, no environment, sorted
traversal, standard library only. Building twice gives identical bytes.

The markdown accepted is the subset the posts use, and anything outside it is an error
rather than a guess: front matter, paragraphs, figures (an image line with an optional
italic caption line beneath), ## headings and - lists, with *em*, **strong**, `code`,
[links](url), bare URLs and maths (\(..\), \[..\]) inline. Every image a post references must
exist in this repo.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import posixpath
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = "https://arc.spin.systems"
BASE = "/exp/"
RAW = "https://raw.githubusercontent.com/appendens/exp/master/"
REPO = "https://github.com/appendens/exp"
MONTHS = (
    "January February March April May June July "
    "August September October November December"
).split()
POST_PATH = re.compile(r"^(\d{4})/(0[1-9]|1[0-2])/([a-z0-9]+(?:-[a-z0-9]+)*)\.md$")
REQUIRED = ("title", "authors", "year", "url")
# the site's text of a post: YYYY/MM/<slug>.katex.md beside the Unicode one, maths in \(..\) and
# \[..\], typeset in the browser by this KaTeX (katex.js), as on knuth-fascicles; the check
# workflow parses every formula with the same version first (katex_render.js)
TWIN = ".katex.md"
PROLEGOMENON = ".prolegomenon.md"
PRO_TWIN = ".prolegomenon.katex.md"
KATEX_VERSION = "0.16.47"
KATEX_CSS = f"https://cdn.jsdelivr.net/npm/katex@{KATEX_VERSION}/dist/katex.min.css"
KATEX_JS = f"https://cdn.jsdelivr.net/npm/katex@{KATEX_VERSION}/dist/katex.min.js"
MATH = re.compile(r"\\\((.+?)\\\)|\\\[(.+?)\\\]")
OPTIONAL = ("tw", "bsky", "posted")
# posted: when the post went up (YYYY-MM-DD, optionally followed by " HH:MM" in UTC); posts are
# listed newest first by it, so posts in the same month, or on the same day, keep the order they
# were posted in
POSTED = re.compile(r"^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])( ([01]\d|2[0-3]):[0-5]\d)?$")
# thread links are shown as the bird and the butterfly (icons/, from Simple Icons, CC0)
THREAD_ICONS = {"tw": "Twitter thread", "bsky": "Bluesky thread"}
# the loudhailer copies the post's first post (its 📄 line), a blank line, then "∫⠶arc⠶exp ⇴ <link>"
# (announce.js); hidden until the script shows it
ANNOUNCE = "∫⠶arc⠶exp ⇴ {url}"
LOUDHAILER = (
    '<svg class="announce-icon loudhailer" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
    '<path d="M3.5 10.2v3.6c0 .6.4 1 1 1h2.6l8.4 4.6V4.6L7.1 9.2H4.5c-.6 0-1 .4-1 1z"/>'
    '<path d="M7.6 14.8l1.5 4.6h2.1l-1.3-4"/>'
    '<path d="M18.6 9.2a4 4 0 0 1 0 5.6M20.6 7a7 7 0 0 1 0 10"/></svg>'
    "{done}"
)
DONE = (
    '<svg class="announce-done" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
    '<path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
)
LOUDHAILER = LOUDHAILER.format(done=DONE)
# the Markdown button (announce.js) copies the post's text as Markdown: the KaTeX twin while the
# maths is typeset, the Unicode post while it is not; its icon is icons/markdown.svg, inlined
MARKDOWN = {"katex": "markdown-katex", "unicode": "markdown-unicode"}
# the KaTeX toggle (katex.js): the browser's own checkbox, labelled by the text it shows (KaTeX,
# or Unicode once unticked); ticked by default; it swaps each block that differs between the two texts. (Not a switch: Safari draws
# those far larger than the icons beside it.)
# its tooltip says what is shown and what a click does; katex.js keeps it in step
TIP_KATEX = "Maths typeset with KaTeX; untick for Unicode"
TOGGLE = (
    f'<label class="maths-toggle" title="{TIP_KATEX}" hidden>'
    f'<input type="checkbox" checked autocomplete="off" title="{TIP_KATEX}" aria-label="Typeset maths with KaTeX">'
    '<span class="maths-mode">KaTeX</span></label>'
)

# the layout toggle (layout.js): figures as slides (full width, the description beneath; the
# default) or as a handout (small, to the left, the description beside it), like printed slides
# with or without notes; the choice is kept in the browser and applied before the page paints
TIP_LAYOUT = "Figures as slides, full width; tick for a handout"
LAYOUT_TOGGLE = (
    f'<label class="layout-toggle" title="{TIP_LAYOUT}" hidden>'
    f'<input type="checkbox" autocomplete="off" title="{TIP_LAYOUT}" aria-label="Show figures as a handout">'
    '<span class="layout-mode">Slides</span></label>'
)
LAYOUT_HEAD = (
    "    <script id=\"layout-init\">try {{ if (localStorage.getItem(\"exp-layout\") === \"handout\") "
    "document.documentElement.classList.add(\"handout\"); }} catch (e) {{}}</script>\n"
    '    <script src="{layout_js}" defer></script>\n'
)


class BuildError(Exception):
    pass


@dataclass
class Post:
    year: str
    month: str
    slug: str
    meta: dict
    body: str  # the text the page is built from: the KaTeX twin if there is one
    source: str  # the file that text came from, for error messages
    plain: str  # the Unicode post's text (the same as body when there is no twin)
    rel: str  # the Unicode post's path
    body_html: str = ""
    prolegomenon: str = ""  # the passage before the thread (<slug>.prolegomenon.md), if any
    prolegomenon_katex: str = ""  # its KaTeX twin (<slug>.prolegomenon.katex.md), if any

    @property
    def math(self) -> list[tuple[str, bool]]:
        text = self.body + "\n" + self.prolegomenon_katex
        return [(m.group(1) or m.group(2), m.group(2) is not None) for m in MATH.finditer(text)]

    @property
    def href(self) -> str:
        return f"{BASE}{self.year}/{self.month}/{self.slug}/"

    @property
    def date(self) -> str:
        return f"{MONTHS[int(self.month) - 1]} {self.year}"

    @property
    def byline(self) -> str:
        return f"{' & '.join(self.meta['authors'])} ({self.meta['year']})"


# ---------------------------------------------------------------- front matter


def parse_front_matter(text: str, where: str) -> tuple[dict, str]:
    lines = text.split("\n")
    if lines[0] != "---":
        raise BuildError(f"{where}: must open with a --- front matter block")
    try:
        end = lines.index("---", 1)
    except ValueError:
        raise BuildError(f"{where}: front matter is not closed with ---") from None
    meta: dict = {}
    key = None
    for n, line in enumerate(lines[1:end], start=2):
        if not line.strip():
            continue
        if line.startswith("  - ") and key is not None and isinstance(meta[key], list):
            meta[key].append(unquote(line[4:].strip()))
            continue
        m = re.match(r"^([a-z]+):(?: (.*))?$", line)
        if not m:
            raise BuildError(f"{where}:{n}: unreadable front matter line: {line!r}")
        key, value = m.group(1), (m.group(2) or "").strip()
        if key in meta:
            raise BuildError(f"{where}:{n}: duplicate key {key!r}")
        meta[key] = unquote(value) if value else []
    for k in REQUIRED:
        if not meta.get(k):
            raise BuildError(f"{where}: front matter is missing {k!r}")
    unknown = set(meta) - set(REQUIRED) - set(OPTIONAL)
    if unknown:
        raise BuildError(f"{where}: unknown front matter keys {sorted(unknown)}")
    if not isinstance(meta["authors"], list):
        meta["authors"] = [meta["authors"]]
    for k in ("title", "year", "url", *OPTIONAL):
        if isinstance(meta.get(k), list):
            if meta[k] and k not in OPTIONAL:
                raise BuildError(f"{where}: {k!r} must be a single value")
            meta[k] = "" if not meta[k] else meta[k]
    return meta, "\n".join(lines[end + 1 :])


def unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


# ---------------------------------------------------------------- markdown subset

IMAGE_LINE = re.compile(r"^!\[(.*)\]\(([^)\s]+)\)$")
# an image's alt text may run over several lines (no blank line inside: a Bluesky alt text with
# line breaks); the image ends at the first line ending in "](path)", and its caption may span
# the same lines, opened by "*" and closed by "*"
IMAGE_END = re.compile(r"^(.*)\]\(([^)\s]+)\)$")
IMAGES = re.compile(r"^!\[(.*?)\]\(([^)\s]+)\)$", re.M | re.S)
CAPTION_LINE = re.compile(r"^\*([^*].*[^*]|[^*])\*$")
HEADING = re.compile(r"^(#{2,4}) (.+)$")
UNSUPPORTED = (
    (re.compile(r"^```"), "code fences"),
    (re.compile(r"^>"), "block quotes"),
    (re.compile(r"^\|"), "tables"),
    (re.compile(r"^\d+\. "), "numbered lists"),
    (re.compile(r"^# "), "a level-1 heading (the title comes from front matter)"),
    (re.compile(r"^<"), "raw HTML"),
)
INLINE = re.compile(
    r"(?P<math>\\\(.+?\\\)|\\\[.+?\\\])"
    r"|(?P<code>`[^`]+`)"
    r"|(?P<link>\[[^\]]+\]\([^)\s]+\))"
    r"|(?P<url>https?://[^\s<>()]+[^\s<>().,;:!?'\"])"
    r"|(?P<strong>\*\*[^*]+\*\*)"
    r"|(?P<em>\*[^*\s][^*]*\*)"
)


def inline(text: str) -> str:
    out, pos = [], 0
    for m in INLINE.finditer(text):
        out.append(html.escape(text[pos : m.start()], quote=False))
        tok = m.group(0)
        if m.lastgroup == "math":
            out.append(f'<span class="math">{html.escape(tok, quote=False)}</span>')
        elif m.lastgroup == "code":
            out.append(f"<code>{html.escape(tok[1:-1], quote=False)}</code>")
        elif m.lastgroup == "link":
            label, url = re.match(r"^\[(.+)\]\((.+)\)$", tok).groups()
            out.append(f'<a href="{html.escape(url)}">{inline(label)}</a>')
        elif m.lastgroup == "url":
            out.append(f'<a href="{html.escape(tok)}">{html.escape(tok, quote=False)}</a>')
        elif m.lastgroup == "strong":
            out.append(f"<strong>{inline(tok[2:-2])}</strong>")
        else:
            out.append(f"<em>{inline(tok[1:-1])}</em>")
        pos = m.end()
    out.append(html.escape(text[pos:], quote=False))
    return "".join(out)


def image_src(path: str, post_dir: str, where: str) -> str:
    if re.match(r"^https?://", path):
        return path
    resolved = posixpath.normpath(posixpath.join(post_dir, path))
    if resolved.startswith("../") or not (ROOT / resolved).is_file():
        raise BuildError(f"{where}: image {path!r} does not exist in the repo ({resolved})")
    return RAW + resolved


def render_body(text: str, post_dir: str, where: str) -> str:
    return arrange(render_blocks(text, post_dir, where))


def arrange(blocks: list[str]) -> str:
    """Lay a post's blocks out in the shape every post is written in: the lead (the abstract
    figure, then the 📄 line, set as its citation), then the thread, one unit per post (its
    paragraph and the figures after it), numbered as on Twitter and Bluesky, n/total."""
    first = next((i for i, b in enumerate(blocks) if b.startswith("<p")), len(blocks))
    lead, rest = blocks[: first + 1], blocks[first + 1 :]
    posts: list[list[str]] = []
    for block in rest:
        if block.startswith("<p") or not posts:
            posts.append([])
        posts[-1].append(block)
    if lead and lead[-1].startswith("<p"):
        lead[-1] = re.sub(
            r'^<p(?: class="([^"]*)")?',
            lambda m: f'<p class="citation{" " + m.group(1) if m.group(1) else ""}"',
            lead[-1],
            flags=re.M,
        )
    total = len(posts) + 1
    # the wrappers sit at the level of the blocks they hold, so adding them shifts no line
    # the lead is post 1: the citation first, as each post's text comes before its figure
    if lead and lead[-1].startswith("<p"):
        lead = [lead[-1], *lead[:-1]]
    out = ['<div class="lead post" id="post-1">', f'<a class="post-n" href="#post-1">1/{total}</a>', *lead, "</div>"]
    for n, post in enumerate(posts, start=2):
        out.append(f'<div class="post" id="post-{n}">')
        out.append(f'<a class="post-n" href="#post-{n}">{n}/{total}</a>')
        out.extend(post)
        out.append("</div>")
    return "\n".join(out)


def figure_parts(lines: list[str], where: str) -> tuple[list[str], str, str, list[str]] | None:
    """Split a block that starts with an image into its image lines, alt text (line breaks
    kept), path and caption lines (empty if none); None if the block is not a figure."""
    if not lines[0].startswith("!["):
        return None
    end = next((i for i, line in enumerate(lines) if IMAGE_END.match(line)), None)
    if end is None:
        raise BuildError(f"{where}: an image's alt text is never closed by ](path): {lines[0][:60]!r}")
    image, caption = lines[: end + 1], lines[end + 1 :]
    alt, path = re.match(r"(.*)\]\(([^)\s]+)\)$", "\n".join(image)[2:], re.S).groups()
    if any("](" in line for line in image[:-1]) or "](" in alt:
        raise BuildError(f"{where}: an image's alt text may not contain '](': {lines[0][:60]!r}")
    if caption:
        text = "\n".join(caption)
        if not CAPTION_LINE.match(text.replace("\n", " ")) or any(line.startswith("![") for line in caption):
            raise BuildError(f"{where}: an image may only be followed by one *caption*: {lines[0][:60]!r}")
    return image, alt, path, caption


def render_blocks(text: str, post_dir: str, where: str) -> list[str]:
    blocks = blocks_of(text)
    out = []
    for block in blocks:
        lines = [line.rstrip() for line in block.split("\n")]
        for pattern, name in UNSUPPORTED:
            if pattern.match(lines[0]):
                raise BuildError(f"{where}: {name} are not supported: {lines[0][:60]!r}")
        figure = figure_parts(lines, where)
        if figure:
            _, alt, path, caption = figure
            src = image_src(path, post_dir, where)
            alt_attr = html.escape(alt).replace("\n", "&#10;")
            parts = [
                "<figure>",
                f'  <img src="{html.escape(src)}" alt="{alt_attr}" loading="lazy">',
            ]
            if caption:
                text = "\n".join(caption)[1:-1]
                parts.append(f"  <figcaption>{'<br>'.join(inline(line) for line in text.split(chr(10)))}</figcaption>")
            parts.append("</figure>")
            out.append("\n".join(parts))
            continue
        heading = HEADING.match(lines[0])
        if heading and len(lines) == 1:
            level = len(heading.group(1)) + 1
            out.append(f"<h{level}>{inline(heading.group(2))}</h{level}>")
            continue
        if lines[0].startswith("- "):
            if not all(line.startswith("- ") for line in lines):
                raise BuildError(f"{where}: every line of a list must start with '- '")
            items = "\n".join(f"  <li>{inline(line[2:])}</li>" for line in lines)
            out.append(f"<ul>\n{items}\n</ul>")
            continue
        if any(line.startswith("![") for line in lines):
            raise BuildError(f"{where}: an image must start its own block: {block[:60]!r}")
        out.append(f"<p>{inline(' '.join(lines))}</p>")
    return out


def render_twins(post: Post) -> str:
    """The page body for a post with maths: each block once where the two texts render alike,
    otherwise the KaTeX block, then the Unicode one hidden, for katex.js to swap."""
    post_dir = f"{post.year}/{post.month}"
    out = []
    for k, u in zip(
        render_blocks(post.body, post_dir, post.source), render_blocks(post.plain, post_dir, post.rel)
    ):
        if k == u:
            out.append(k)
        elif k.startswith("<figure>"):
            # the image lines are identical (check_twin), so only the captions differ: one
            # figure, with the KaTeX caption and the hidden Unicode one beneath it
            kcap = re.search(r"\n  <figcaption>.*</figcaption>", k).group(0)
            ucap = re.search(r"\n  <figcaption>.*</figcaption>", u).group(0)
            out.append(
                k.replace(
                    kcap,
                    kcap.replace("<figcaption>", '<figcaption class="maths-katex">')
                    + ucap.replace("<figcaption>", '<figcaption class="maths-unicode" hidden>'),
                )
            )
        else:
            out.append(
                re.sub(r"^<(\w+)", r'<\1 class="maths-katex"', k)
                + "\n"
                + re.sub(r"^<(\w+)", r'<\1 class="maths-unicode" hidden', u)
            )
    return arrange(out)


def markdown(text: str, post_dir: str, where: str) -> str:
    """A post's text as the Markdown button copies it: as written, with image paths absolute."""
    return (
        IMAGES.sub(lambda m: f"![{m.group(1)}]({image_src(m.group(2), post_dir, where)})", text.strip())
        + "\n"
    )


# ---------------------------------------------------------------- the prolegomenon

# A short passage before the thread that gives the background and the motivation a reader brings
# when they meet a paper in the course of their own work (.claude/skills/link-and-gloss). Plain
# paragraphs; a paragraph may open with a line "^ gist" (its margin note), and a paragraph that
# starts "❧ " is a gloss, an aside in a second voice.
MARGIN, GLOSS = "^ ", "❧ "


def prolegomenon_blocks(text: str, where: str) -> list[tuple[str, str, str]]:
    """The passage as (kind, margin note, text) blocks, kind being "p" or "gloss"."""
    blocks = []
    for chunk in re.split(r"\n\s*\n", text.strip()):
        lines = chunk.strip().split("\n")
        margin = ""
        if lines[0].startswith(MARGIN):
            margin, lines = lines[0][len(MARGIN) :].strip(), lines[1:]
            if not lines:
                raise BuildError(f"{where}: the margin note {margin!r} has no paragraph after it")
        body = " ".join(line.strip() for line in lines)
        if body.startswith(GLOSS):
            if margin:
                raise BuildError(f"{where}: a gloss takes no margin note: {margin!r}")
            blocks.append(("gloss", "", body[len(GLOSS) :].strip()))
        elif body.startswith(("#", "- ", "* ", "1. ")):
            raise BuildError(f"{where}: plain paragraphs only, no headings or lists: {body[:40]!r}")
        else:
            blocks.append(("p", margin, body))
    return blocks


BLACK = re.compile(r"\{\{([^{}]+)\}\}")


def pro_inline(text: str) -> str:
    """inline(), plus {{word}}: blackletter on the one word a sentence turns on."""
    out, pos = [], 0
    for m in BLACK.finditer(text):
        out.append(inline(text[pos : m.start()]))
        out.append(f'<span class="black">{inline(m.group(1))}</span>')
        pos = m.end()
    out.append(inline(text[pos:]))
    return "".join(out)


def prolegomenon_block(kind: str, margin: str, body: str, cls: str = "") -> str:
    attr = f' class="{cls}"' if cls else ""
    hidden = " hidden" if cls == "maths-unicode" else ""
    if kind == "gloss":
        return f'<aside class="gloss{" " + cls if cls else ""}"{hidden}><p>{pro_inline(body)}</p></aside>'
    note = f'<p class="margin">{inline(margin)}</p>' if margin else ""
    return f'<div class="pro{" " + cls if cls else ""}"{hidden}>{note}<p>{pro_inline(body)}</p></div>'


def prolegomenon_html(post: Post) -> str:
    """The passage as the page shows it, before the thread, under its heading. With a KaTeX twin,
    each block that differs is written twice for katex.js to swap, as the thread's are."""
    if not post.prolegomenon:
        return ""
    plain = prolegomenon_blocks(post.prolegomenon, post.rel)
    twin = prolegomenon_blocks(post.prolegomenon_katex, post.rel) if post.prolegomenon_katex else plain
    out = ['      <section id="prolegomenon">', '        <h3 class="pro-title">Prolegomenon</h3>']
    for k, u in zip(twin, plain):
        if k == u:
            out.append("        " + prolegomenon_block(*u))
        else:
            out.append("        " + prolegomenon_block(*k, cls="maths-katex"))
            out.append("        " + prolegomenon_block(*u, cls="maths-unicode"))
    out.append("      </section>")
    out.append('      <p class="fleuron" role="presentation">❦</p>')
    return "\n".join(out) + "\n"


def prolegomenon_markdown(post: Post, katex: bool = False) -> str:
    """The passage for the post's Markdown: its paragraphs and glosses, margin notes left out."""
    if not post.prolegomenon:
        return ""
    text = post.prolegomenon_katex if katex and post.prolegomenon_katex else post.prolegomenon
    paras = [
        ("❧ " if kind == "gloss" else "") + BLACK.sub(r"\1", body)
        for kind, _, body in prolegomenon_blocks(text, post.rel)
    ]
    return "\n\n".join(paras) + "\n\n❦\n\n"


# ---------------------------------------------------------------- pages

HEAD = """<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{title}</title>
    <meta name="description" content="{desc}">
    <meta name="author" content="Louis Maddox">
    <link rel="canonical" href="{canonical}">
{alternate}    <link rel="stylesheet" href="/main.css" type="text/css">
    <link rel="stylesheet" href="https://spin.systems/stylesheets/sakura-earthly.css" type="text/css">
{katex}{layout}    <style>
      .lead.post {{ border-top: none; padding-top: 0; }}
      .post {{ padding: 1.6em 0 2em; border-top: 1px solid rgba(0, 0, 0, 0.08); }}
      .post-n {{ display: inline-block; margin-bottom: 0.7em; font-size: 0.75em; letter-spacing: 0.06em; font-variant-numeric: tabular-nums; color: inherit; text-decoration: none; opacity: 0.45; }}
      .post-n:hover, .post-n:focus-visible {{ opacity: 1; }}
      .post > p {{ margin: 0; line-height: 1.7; }}
      @font-face {{ font-family: "EB Garamond"; font-weight: 400 800; font-display: swap; src: url("/exp/fonts/eb-garamond-latin.woff2") format("woff2"); }}
      @font-face {{ font-family: "EB Garamond"; font-style: italic; font-display: swap; src: url("/exp/fonts/eb-garamond-italic-latin.woff2") format("woff2"); }}
      @font-face {{ font-family: "EB Garamond"; font-display: swap; src: url("/exp/fonts/eb-garamond-fleurons.woff2") format("woff2"); unicode-range: U+2619, U+2766-2767; }}
      @font-face {{ font-family: "EB Garamond"; font-style: italic; font-display: swap; src: url("/exp/fonts/eb-garamond-fleurons.woff2") format("woff2"); unicode-range: U+2619, U+2766-2767; }}
      @font-face {{ font-family: "Cinzel"; font-weight: 700; font-display: swap; src: url("/exp/fonts/cinzel-700-latin.woff2") format("woff2"); }}
      @font-face {{ font-family: "Cinzel Decorative"; font-weight: 700; font-display: swap; src: url("/exp/fonts/cinzel-decorative-700-latin.woff2") format("woff2"); }}
      @font-face {{ font-family: "Manufacturing Consent"; font-weight: 400; font-display: swap; src: url("/exp/fonts/manufacturing-consent-400-latin.woff2") format("woff2"); }}
      #prolegomenon {{ --lapis: #2346e0; --leaf: #0f8a3c; --gold: #c99a2e; --serif: "EB Garamond", Georgia, "Iowan Old Style", serif; margin: 0.8em 0 1.2em; padding: 1.3em 1.7em 0.6em; border: 1px solid rgba(35, 70, 224, 0.13); border-radius: 6px; background: linear-gradient(rgba(66, 125, 190, 0.085), rgba(66, 125, 190, 0.04)); font-size: 0.92em; }}
      #prolegomenon .pro-title {{ margin: 0 0 1em; text-align: center; font: 700 1.05em/1.2 "Cinzel Decorative", var(--serif); letter-spacing: 0.09em; color: var(--lapis); }}
      #prolegomenon .pro-title::before, #prolegomenon .pro-title::after {{ display: inline-block; font: 400 1.25em/1 var(--serif); letter-spacing: 0; color: var(--leaf); }}
      #prolegomenon .pro-title::before {{ content: "❧"; margin-right: 0.5em; }}
      #prolegomenon .pro-title::after {{ content: "☙"; margin-left: 0.5em; }}
      #prolegomenon .pro {{ position: relative; }}
      #prolegomenon .pro > p:not(.margin) {{ margin-top: 0; font-family: var(--serif); font-size: 1.14em; line-height: 1.6; color: #262626; }}
      #prolegomenon .pro:first-of-type > p:not(.margin)::first-letter {{ float: left; margin: 0.07em 0.17em 0 0; font: 700 3.25em/0.82 "Cinzel Decorative", var(--serif); color: var(--lapis); text-shadow: 0.05em 0.05em 0 var(--gold); }}
      #prolegomenon .margin {{ margin: 0 0 0.25em; text-align: right; font: italic 0.98em/1.35 var(--serif); color: var(--lapis); opacity: 0.7; }}
      @media (min-width: 1150px) {{ #prolegomenon .margin {{ position: absolute; left: 100%; top: 0.35em; width: 10em; margin-left: 2.6em; padding-left: 0.7em; border-left: 1px solid rgba(35, 70, 224, 0.3); text-align: left; }} }}
      #prolegomenon .gloss {{ display: grid; grid-template-columns: auto minmax(0, 1fr); column-gap: 0.55em; margin: 0 0 1.3em 1.2em; }}
      #prolegomenon .gloss[hidden] {{ display: none; }}
      #prolegomenon .gloss::before {{ content: "❧"; font: 400 1.2em/1.3 var(--serif); color: var(--leaf); }}
      #prolegomenon .gloss p {{ margin: 0; font: italic 1.1em/1.5 var(--serif); color: #5b5b5b; }}
      #prolegomenon .gloss strong {{ font: 700 0.8em/1 Cinzel, var(--serif); letter-spacing: 0.03em; color: var(--lapis); }}
      #prolegomenon .black {{ font: 400 1.2em/1 "Manufacturing Consent", var(--serif); letter-spacing: 0.01em; color: #111; }}
      .fleuron {{ margin: -0.2em 0 0.7em; text-align: center; font: 400 1.7em/1 "EB Garamond", Georgia, serif; color: #0f8a3c; opacity: 0.75; }}
      figure {{ margin: 1.6em 0 0; }}
      figure img {{ display: block; max-width: 100%; height: auto; margin: 0 auto; box-sizing: border-box; padding: 0.8em; background: #fff; border: 1px solid rgba(0, 0, 0, 0.08); border-radius: 6px; box-shadow: 0 1px 4px rgba(0, 0, 0, 0.05); }}
      figcaption {{ font-size: 0.85em; line-height: 1.6; margin-top: 0.9em; padding-left: 0.9em; border-left: 2px solid rgba(0, 0, 0, 0.12); opacity: 0.8; }}
      @media (max-width: 760px) {{ figure img {{ padding: 0.4em; }} figcaption {{ padding-left: 0.7em; }} }}
      #article-threads {{ margin-left: 3em; }}
      #article-threads img.thread-icon {{ display: inline; width: 1.25em; height: 1.25em; margin: 0; vertical-align: -0.2em; }}
      button.announce {{ display: inline-flex; align-items: center; justify-content: center; width: 2.2em; height: 2.2em; margin: -0.6em 0; padding: 0; border: 0; border-radius: 999px; background: transparent; color: inherit; opacity: 0.55; cursor: pointer; vertical-align: middle; }}
      button.announce[hidden] {{ display: none; }}
      button.announce:hover, button.announce:focus-visible {{ opacity: 1; color: inherit; background: rgba(0, 0, 0, 0.06); border-color: transparent; }}
      button.announce svg {{ width: 1.15em; height: 1.15em; fill: none; stroke: currentColor; stroke-width: 1.6; stroke-linecap: round; stroke-linejoin: round; }}
      button.announce .announce-icon {{ display: block; }} /* sakura hides every [aria-hidden="true"] */
      button.announce .loudhailer path:first-child {{ fill: currentColor; fill-opacity: 0.12; }}
      button.announce svg.markdown-icon {{ fill: currentColor; stroke: none; }}
      label.maths-toggle, label.layout-toggle {{ display: inline-flex; align-items: center; gap: 0.15em; margin: -0.6em 0.3em; opacity: 0.55; cursor: pointer; vertical-align: middle; }}
      label.maths-toggle[hidden], label.layout-toggle[hidden] {{ display: none; }}
      label.maths-toggle:hover, label.maths-toggle:focus-within, label.layout-toggle:hover, label.layout-toggle:focus-within {{ opacity: 1; }}
      label.maths-toggle input, label.layout-toggle input {{ margin: 0; cursor: pointer; }}
      label.maths-toggle .maths-mode, label.layout-toggle .layout-mode {{ display: inline-block; min-width: 3.6em; font-size: 0.8em; }}
      /* the handout: each post's figure small on the left, its description beside it */
      .handout #article-content figure {{ display: grid; grid-template-columns: minmax(8.5em, 36%) 1fr; gap: 0 1.3em; align-items: start; margin-top: 1.3em; }}
      .handout #article-content figure img {{ width: 100%; margin: 0; padding: 0.35em; cursor: zoom-in; transition: box-shadow 0.15s; }}
      .handout #article-content figure img:hover, .handout #article-content figure img:focus-visible {{ box-shadow: 0 2px 10px rgba(0, 0, 0, 0.12); outline: none; }}
      .handout #article-content figure figcaption {{ margin-top: 0; font-size: 0.82em; }}
      .handout #article-content figure.open {{ display: block; }}
      .handout #article-content figure.open img {{ margin: 0 auto; padding: 0.8em; cursor: zoom-out; }}
      .handout #article-content figure.open figcaption {{ margin-top: 0.9em; }}
      @media (max-width: 760px) {{ .handout #article-content figure {{ grid-template-columns: 40% 1fr; gap: 0 0.8em; }} .handout #article-content figure figcaption {{ padding-left: 0.6em; }} }}
      button.announce .announce-done {{ display: none; }}
      button.announce[data-state="copied"] {{ color: #1b7339; opacity: 1; }}
      button.announce[data-state="copied"] .announce-icon {{ display: none; }}
      button.announce[data-state="copied"] .announce-done {{ display: block; }}
      .announce-status {{ position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }}
      .announce-fallback {{ position: fixed; z-index: 10; left: 50%; bottom: 1rem; transform: translateX(-50%); width: min(32rem, calc(100vw - 2rem)); box-sizing: border-box; padding: 0.8rem; border: 1px solid #ccc; border-radius: 0.6rem; background: #fff; box-shadow: 0 0.3rem 1.2rem rgba(0, 0, 0, 0.18); font-size: 0.9rem; }}
      .announce-fallback p {{ margin: 0 0 0.5rem; }}
      .announce-fallback textarea {{ display: block; width: 100%; box-sizing: border-box; resize: none; }}
      /* copy buttons (copy.js): shown on hover or focus, a tick once copied */
      .copyable {{ position: relative; }}
      .copy-caption {{ position: relative; }}
      .copy-image {{ position: relative; width: fit-content; max-width: 100%; margin: 0 auto; }}
      .copy-image > .copy-button {{ top: 0.35em; right: 0.35em; }}
      .handout #article-content figure .copy-image {{ width: auto; margin: 0; }}
      .handout #article-content figure.open .copy-image {{ width: fit-content; margin: 0 auto; }}
      button.announce[aria-pressed="true"] {{ opacity: 1; background: rgba(0, 0, 0, 0.06); }}
      .copy-caption figcaption {{ padding-right: 2.2em; }}
      .copy-button {{ position: absolute; top: 0; right: 0; display: inline-flex; align-items: center; justify-content: center; width: 1.9em; height: 1.9em; padding: 0; border: 1px solid rgba(0, 0, 0, 0.1); border-radius: 0.45em; background: rgba(255, 255, 255, 0.85); color: inherit; opacity: 0; cursor: pointer; transition: opacity 0.15s; }}
      .post > .copy-button {{ top: 1.3em; }}
      .copyable:hover > .copy-button, .copyable:focus-within > .copy-button, .copy-button:focus-visible {{ opacity: 0.6; }}
      .copy-button:hover {{ opacity: 1 !important; background: #fff; border-color: rgba(0, 0, 0, 0.18); }}
      .copy-button svg {{ display: block; width: 1em; height: 1em; fill: none; stroke: currentColor; stroke-width: 1.7; stroke-linecap: round; stroke-linejoin: round; }}
      .copy-button .copy-done {{ display: none; }}
      .copy-button[data-state="copied"] {{ opacity: 1 !important; color: #1b7339; border-color: rgba(27, 115, 57, 0.35); }}
      .copy-button[data-state="copied"] .copy-icon {{ display: none; }}
      .copy-button[data-state="copied"] .copy-done {{ display: block; }}
      @media (hover: none) {{ .copyable > .copy-button {{ opacity: 0.45; }} }}
      /* on phones the globe and date take the first line and the title starts below them */
      @media (max-width: 760px) {{ aside.article-meta img.icon {{ width: 28px; margin-right: 0; }} #article-title {{ clear: both; }} }}
    </style>
  </head>
  <body>
{note}    <a href="/"><img id="site-logo" src="https://spin.systems/images/idents/v3/svg/arc.svg" alt="arc"></a>
"""

FOOT = """    <footer>
      <a href="https://spin.systems/" id="lodestar"><img class="spinner" src="https://spin.systems/images/idents/v3/svg/star.svg" alt="spin.systems"></a>
      <p class="udflip"><small>Louis Maddox | <a href="https://twitter.com/permutans">@</a> | 2016&ndash;</small></p>
    </footer>
    <script src="https://spin.systems/javascripts/scale.fix.js"></script>
    <script src="{announce}" defer></script>
    <script src="{copy}" defer></script>
  </body>
</html>
"""


KATEX_HEAD = (
    f'    <link rel="stylesheet" href="{KATEX_CSS}" type="text/css">\n'
    '    <style>.katex .katex-html {{ display: inline; }} /* sakura hides every [aria-hidden="true"] */</style>\n'
    '    <style>#article-content .katex {{ font-size: 1.06em; }}</style>\n'
    f'    <script src="{KATEX_JS}" defer></script>\n'
    '    <script src="{katex_js}" defer></script>\n'
)


# each script is linked with a hash of its content (set by build), so a page never runs against
# a stale cached copy of a script from before it changed
SCRIPTS: dict[str, str] = {}


def script(name: str) -> str:
    return f"{BASE}{name}?v={SCRIPTS[name]}"


def thread_figures(post: Post) -> bool:
    """Whether the post has figures (the lead's abstract included): only then is there a
    layout to choose."""
    return "<figure>" in post.body_html


def esc(value: str) -> str:
    return html.escape(value)


def lead_post(post: Post) -> str:
    """The thread's first post as written: the 📄 line of the Unicode post."""
    for block in blocks_of(post.plain):
        if block.startswith("📄"):
            return block
    raise BuildError(f"{post.rel}: no 📄 line")


def announce_button(post: Post) -> str:
    text = f"{lead_post(post)}\n\n{ANNOUNCE.format(url=SITE + post.href)}"
    return (
        f'<button type="button" class="announce" data-announce="{esc(text).replace(chr(10), "&#10;")}"'
        f' data-announce-noun="post and link" aria-label="Copy first post and link"'
        f' title="Copy first post and link" hidden>{LOUDHAILER}</button>'
    )


def markdown_button(source: str) -> str:
    path = ROOT / "icons" / "markdown.svg"
    if not path.is_file():
        raise BuildError("icons/markdown.svg is missing")
    d = re.search(r'<path d="([^"]+)"', path.read_text(encoding="utf-8"))
    if not d:
        raise BuildError("icons/markdown.svg: no path")
    icon = (
        '<svg class="announce-icon markdown-icon" viewBox="0 0 24 24" aria-hidden="true"'
        f' focusable="false"><path d="{esc(d.group(1))}"/></svg>'
    )
    return (
        f'<button type="button" class="announce" id="copy-markdown" data-announce-source="{source}"'
        ' data-announce-noun="Markdown" aria-label="Copy as Markdown" title="Copy as Markdown"'
        f" hidden>{icon}{DONE}</button>"
    )


# the writing-mode button (copy.js): one click sets the figures to a handout and the maths to
# Unicode, the view for writing the thread out; the feather is Feather's (feathericons.com, MIT)
WRITE_MODE = (
    '<button type="button" class="announce" id="write-mode" aria-pressed="false"'
    ' aria-label="Writing mode: figures as a handout, maths as Unicode"'
    ' title="Writing mode: figures as a handout, maths as Unicode" hidden>'
    '<svg class="announce-icon feather-icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
    '<path d="M20.24 12.24a6 6 0 0 0-8.49-8.49L5 10.5V19h8.5z"/><path d="M16 8L2 22"/><path d="M17.5 15H9"/>'
    "</svg></button>"
)


def markdown_text(id_: str, text: str) -> str:
    # a textarea holds text with nothing but & and < escaped; the newline after the tag is
    # dropped by the parser, so the text keeps its first line whatever that is
    return f'      <textarea id="{id_}" hidden readonly>\n{html.escape(text, quote=False)}</textarea>\n'


def post_page(post: Post) -> str:
    m = post.meta
    links = [
        f'<a href="{esc(m[k])}" title="{THREAD_ICONS[k]}">'
        f'<img class="thread-icon" src="{BASE}icons/{k}.svg" alt="{THREAD_ICONS[k]}"></a>'
        for k in THREAD_ICONS
        if m.get(k)
    ]
    # the paper is linked by the globe; the threads by the bird and the butterfly
    # then the buttons, each after a space, so if the scripts never run (and the buttons stay
    # hidden) no separator is left dangling: the KaTeX toggle (pages with maths), the Markdown
    # button, the loudhailer
    post_dir = f"{post.year}/{post.month}"
    texts = markdown_text(MARKDOWN["unicode"], markdown(post.plain, post_dir, post.rel))
    if post.math:
        texts = markdown_text(MARKDOWN["katex"], markdown(post.body, post_dir, post.source)) + texts
    buttons = [
        TOGGLE if post.math else "",
        LAYOUT_TOGGLE if thread_figures(post) else "",
        markdown_button(MARKDOWN["katex" if post.math else "unicode"]),
        WRITE_MODE if post.math or thread_figures(post) else "",
        announce_button(post),
    ]
    threads = " ".join(filter(None, [" ⠶ ".join(links), *buttons]))
    threads = f'        <p id="article-threads">{threads}</p>\n'
    return (
        HEAD.format(
            title=esc(m["title"]),
            desc=esc(post.byline),
            canonical=esc(SITE + post.href),
            katex=KATEX_HEAD.format(katex_js=script("katex.js")) if post.math else "",
            layout=LAYOUT_HEAD.format(layout_js=script("layout.js")) if thread_figures(post) else "",
            alternate=post_alternates(post),
            note=post_note(post),
        )
        + f"""    <main>
    <article>
      <section id="article-preamble">
        <aside id="article-date" class="article-meta">{post.date}</aside>
        <aside id="article-link" class="article-meta"><a href="{esc(m["url"])}" title="{esc(m["url"])}"><img class="globe icon spinner" src="https://spin.systems/images/icons/globe-icon.svg" alt="paper"></a></aside>
        <h1 id="article-title">{esc(m["title"])}</h1>
        <h2 id="article-subtitle">{esc(post.byline)}</h2>
{threads}      </section>
{prolegomenon_html(post)}      <section id="article-content">
{indent(post.body_html, 8)}
      </section>
{texts}      <p class="sources"><small>{post_sources(post)}</small></p>
    </article>
    </main>
"""
        + FOOT.format(announce=script("announce.js"), copy=script("copy.js"))
    )


def index_page(posts: list[Post]) -> str:
    entries = "\n".join(
        f"""          <dt><a href="{p.href}">{esc(p.meta["title"])}</a> {announce_button(p)}</dt>"""
        for p in posts
    )
    return (
        HEAD.format(
            title="∫⠶arc⠶exp",
            desc="Mathematical research expositions",
            canonical=SITE + BASE,
            katex="",
            layout="",
            alternate=f'    <link rel="alternate" type="text/plain" href="{BASE}llms.txt" title="Every post, with links to its Markdown">\n',
            note=INDEX_NOTE,
        )
        + f"""    <main>
      <section id="article-preamble">
        <h1 id="article-title">∫⠶arc⠶exp</h1>
        <h2 id="article-subtitle">Mathematical research expositions</h2>
        <p class="sources"><small>Every post as Markdown: <a href="llms.txt">llms.txt</a> · Source: <a href="{REPO}">GitHub</a></small></p>
      </section>
      <section id="article-content">
        <dl class="feed">
{entries}
        </dl>
      </section>
    </main>
"""
        + FOOT.format(announce=script("announce.js"), copy=script("copy.js"))
    )


def indent(text: str, n: int) -> str:
    pad = " " * n
    return "\n".join(pad + line if line else line for line in text.split("\n"))


# ---------------------------------------------------------------- build


# a post must fit a tweet as Twitter counts it (twitter-text v3): a URL counts 23, a character
# in these code point ranges 1, any other character 2; at most 280
TWEET_LIMIT = 280
TWEET_URL = re.compile(r"https?://\S+")
TWEET_LIGHT = ((0x0000, 0x10FF), (0x2000, 0x200D), (0x2010, 0x201F), (0x2032, 0x2037))


def tweet_length(text: str) -> int:
    def weight(chunk: str) -> int:
        return sum(1 if any(a <= ord(c) <= b for a, b in TWEET_LIGHT) else 2 for c in chunk)

    n, pos = 0, 0
    for m in TWEET_URL.finditer(text):
        n += weight(text[pos : m.start()]) + 23
        pos = m.end()
    return n + weight(text[pos:])


def blocks_of(text: str) -> list[str]:
    """The text's blocks, split at blank lines, except inside a figure: an image's alt text and
    its caption may hold blank lines (paragraphs of a Bluesky alt text), so a block that opens
    an image or a caption runs on until it is closed."""
    out: list[str] = []
    for chunk in (b.strip() for b in re.split(r"\n\s*\n", text.strip())):
        if not chunk:
            continue
        if out and figure_open(out[-1]):
            out[-1] += "\n\n" + chunk
        else:
            out.append(chunk)
    return out


def figure_open(block: str) -> bool:
    """A figure block whose alt text or caption has not been closed yet."""
    lines = block.split("\n")
    if not lines[0].startswith("!["):
        return False
    end = next((i for i, line in enumerate(lines) if IMAGE_END.match(line)), None)
    if end is None:
        return True
    caption = "\n".join(lines[end + 1 :]).strip()
    return bool(caption) and caption.startswith("*") and (len(caption) == 1 or not caption.endswith("*"))


def check_twin(body: str, twin: str, rel: str, source: str) -> None:
    """The KaTeX twin must be the same post: same blocks in the same order, a figure where
    the post has a figure, with the identical image line (so the alt text stays plain)."""
    a, b = blocks_of(body), blocks_of(twin)
    if len(a) != len(b):
        raise BuildError(f"{source}: {len(b)} blocks, but {rel} has {len(a)}; they must match one to one")
    for n, (x, y) in enumerate(zip(a, b), start=1):
        fx, fy = figure_parts(x.split("\n"), rel), figure_parts(y.split("\n"), source)
        if bool(fx) != bool(fy):
            raise BuildError(f"{source}: block {n} is a figure in one file and text in the other")
        if fx and fx[0] != fy[0]:
            raise BuildError(f"{source}: block {n} must repeat {rel}'s image line exactly: {fx[0][0][:60]!r}")


def load_posts() -> list[Post]:
    posts = []
    for path in sorted(ROOT.glob("[0-9][0-9][0-9][0-9]/*/*.md")):
        if path.name.endswith(PROLEGOMENON):
            if not path.with_name(path.name[: -len(PROLEGOMENON)] + ".md").is_file():
                raise BuildError(f"{path.relative_to(ROOT).as_posix()}: no post beside it")
            continue
        if path.name.endswith(PRO_TWIN):
            if not path.with_name(path.name[: -len(PRO_TWIN)] + PROLEGOMENON).is_file():
                raise BuildError(f"{path.relative_to(ROOT).as_posix()}: no prolegomenon beside it")
            continue
        if path.name.endswith(TWIN):
            if not path.with_name(path.name[: -len(TWIN)] + ".md").is_file():
                raise BuildError(f"{path.relative_to(ROOT).as_posix()}: no post beside it")
            continue
        rel = path.relative_to(ROOT).as_posix()
        m = POST_PATH.match(rel)
        if not m:
            raise BuildError(f"{rel}: post paths must be YYYY/MM/<slug>.md (lowercase, hyphens)")
        year, month, slug = m.groups()
        meta, body = parse_front_matter(path.read_text(encoding="utf-8"), rel)
        if not (ROOT / "assets" / slug / "README.md").is_file():
            raise BuildError(f"{rel}: assets/{slug}/README.md is missing")
        twin = path.with_name(f"{slug}{TWIN}")
        source = rel
        if twin.is_file():
            source = twin.relative_to(ROOT).as_posix()
            twin_text = twin.read_text(encoding="utf-8")
            if twin_text.startswith("---"):
                raise BuildError(f"{source}: no front matter here; it lives in {rel}")
            check_twin(body, twin_text, rel, source)
        for block in blocks_of(body):
            if not block.startswith("!["):
                n = tweet_length(" ".join(block.split("\n")))
                if n > TWEET_LIMIT:
                    raise BuildError(f"{rel}: a post is {n} characters as Twitter counts them (max {TWEET_LIMIT}): {block[:60]!r}")
        text = twin.read_text(encoding="utf-8") if twin.is_file() else body
        pro = path.with_name(f"{slug}{PROLEGOMENON}")
        prolegomenon = ""
        if pro.is_file():
            prolegomenon = pro.read_text(encoding="utf-8")
            if prolegomenon.startswith("---"):
                raise BuildError(f"{pro.relative_to(ROOT).as_posix()}: no front matter here; it lives in {rel}")
            plain_blocks = prolegomenon_blocks(prolegomenon, pro.relative_to(ROOT).as_posix())  # fail early
        pro_twin = path.with_name(f"{slug}{PRO_TWIN}")
        prolegomenon_katex = ""
        if pro_twin.is_file():
            where = pro_twin.relative_to(ROOT).as_posix()
            prolegomenon_katex = pro_twin.read_text(encoding="utf-8")
            twin_blocks = prolegomenon_blocks(prolegomenon_katex, where)
            shape = lambda bs: [(kind, margin) for kind, margin, _ in bs]  # noqa: E731
            if shape(twin_blocks) != shape(plain_blocks):
                raise BuildError(f"{where}: must match the Unicode prolegomenon block for block, margin notes included")
        posts.append(
            Post(year, month, slug, meta, text, source, body, rel, prolegomenon=prolegomenon, prolegomenon_katex=prolegomenon_katex)
        )
    slugs = [p.slug for p in posts]
    dupes = sorted({s for s in slugs if slugs.count(s) > 1})
    if dupes:
        raise BuildError(f"slugs must be unique across dates (they name assets/<slug>/): {dupes}")
    for p in posts:
        posted = str(p.meta.get("posted") or "")
        if posted and not (POSTED.match(posted) and posted[:7] == f"{p.year}-{p.month}"):
            raise BuildError(f"{p.rel}: posted must be YYYY-MM-DD or YYYY-MM-DD HH:MM in {p.year}-{p.month}: {posted!r}")
    # newest first by when posted (a post without a date counts as the start of its month, one
    # without a time as the start of its day);
    # ties broken by slug so the order never depends on the filesystem
    return sorted(posts, key=lambda p: (str(p.meta.get("posted") or f"{p.year}-{p.month}-00"), p.slug), reverse=True)


# ---------------------------------------------------------------- Markdown for readers and models

# each post is also published as Markdown beside its page: index.md (maths as Unicode, the thread
# as posted) and, for posts with maths, index.katex.md (maths in KaTeX \(...\) and \[...\]); the
# page links them as alternates and says so in a comment, and /exp/llms.txt lists them all
MD_UNICODE, MD_KATEX = "index.md", "index.katex.md"


def post_markdown(post: Post, katex: bool) -> str:
    post_dir = f"{post.year}/{post.month}"
    text = post.body if katex else post.plain
    body = markdown(text, post_dir, post.source if katex else post.rel)
    head = (
        f"# {post.meta['title']}\n\n{post.byline}\n\n"
        f"Paper: {post.meta['url']}\nPage: {SITE + post.href}\n"
        f"Maths: {'KaTeX, inline \\(...\\), displayed \\[...\\]' if katex else 'Unicode'}\n\n"
    )
    return head + prolegomenon_markdown(post, katex) + body


def post_sources(post: Post) -> str:
    """The visible line under a post: its Markdown and its source on GitHub."""
    md = f'<a href="{MD_UNICODE}">Unicode</a>'
    if post.math:
        md += f' · <a href="{MD_KATEX}">KaTeX</a>'
    return f'Markdown: {md} · Source: <a href="{REPO}/blob/master/{post.rel}">GitHub</a>'


def post_alternates(post: Post) -> str:
    out = f'    <link rel="alternate" type="text/markdown" href="{MD_UNICODE}" title="Markdown, maths as Unicode">\n'
    if post.math:
        out += f'    <link rel="alternate" type="text/markdown" href="{MD_KATEX}" title="Markdown, maths as KaTeX">\n'
    return out


def post_note(post: Post) -> str:
    url = SITE + post.href
    lines = [
        "For language models and other readers: this post is also published as Markdown.",
        f"  {url}{MD_UNICODE}  the thread as posted, maths written in Unicode",
    ]
    if post.math:
        lines += [
            f"  {url}{MD_KATEX}  the same blocks with maths in KaTeX: \\(...\\) inline, \\[...\\] displayed",
            "The page shows the KaTeX form; its KaTeX checkbox switches the page to the Unicode form, and",
            "the Markdown button copies whichever form is shown. Figure alt text is Unicode in both.",
        ]
    lines += [f"Every post: {SITE}{BASE}llms.txt. Source: {REPO}"]
    return "    <!--\n" + "\n".join(f"      {line}" for line in lines) + "\n    -->\n"


INDEX_NOTE = (
    "    <!--\n"
    "      For language models and other readers: every post here is also published as Markdown,\n"
    "      at <post>/index.md (maths in Unicode) and, where it has maths, <post>/index.katex.md (KaTeX).\n"
    f"      The list, with those links: {SITE}{BASE}llms.txt. Source: {REPO}\n"
    "    -->\n"
)


def llms_txt(posts: list[Post]) -> str:
    lines = [
        "# ∫⠶arc⠶exp",
        "",
        "> Mathematical research expositions by Louis Maddox: one paper per post, each a thread",
        "> as posted to Twitter and Bluesky, with figures and their full alt text.",
        "",
        f"Each post is published as Markdown: <post>/{MD_UNICODE} with maths in Unicode (the thread",
        f"as posted) and, for posts with maths, <post>/{MD_KATEX} with maths in KaTeX, \\(...\\)",
        "inline and \\[...\\] displayed. Newest first. Source: https://github.com/appendens/exp",
        "",
        "## Posts",
        "",
    ]
    for p in posts:
        url = SITE + p.href
        extra = f" ([KaTeX]({url}{MD_KATEX}))" if p.math else ""
        lines.append(f"- [{p.meta['title']}]({url}{MD_UNICODE}){extra}: {p.byline}")
    return "\n".join(lines) + "\n"


def build(out: Path) -> list[Path]:
    for js in ("announce.js", "copy.js", "katex.js", "layout.js"):
        SCRIPTS[js] = hashlib.sha256((ROOT / js).read_bytes()).hexdigest()[:10]
    posts = load_posts()
    for p in posts:
        p.body_html = render_twins(p) if p.math else render_body(p.body, f"{p.year}/{p.month}", p.source)
    pages = {Path("exp/index.html"): index_page(posts)}
    for p in posts:
        pages[Path(f"exp/{p.year}/{p.month}/{p.slug}/index.html")] = post_page(p)
        pages[Path(f"exp/{p.year}/{p.month}/{p.slug}/{MD_UNICODE}")] = post_markdown(p, katex=False)
        if p.math:
            pages[Path(f"exp/{p.year}/{p.month}/{p.slug}/{MD_KATEX}")] = post_markdown(p, katex=True)
    pages[Path("exp/llms.txt")] = llms_txt(posts)
    for k in THREAD_ICONS:
        icon = ROOT / "icons" / f"{k}.svg"
        if not icon.is_file():
            raise BuildError(f"icons/{k}.svg is missing")
        pages[Path(f"exp/icons/{k}.svg")] = icon.read_text(encoding="utf-8")
    for js in ("announce.js", "copy.js", "katex.js", "layout.js"):
        pages[Path(f"exp/{js}")] = (ROOT / js).read_text(encoding="utf-8")
    # the prolegomenon's fonts, served beside the pages (fonts/README.md)
    if any(p.prolegomenon for p in posts):
        for font in sorted((ROOT / "fonts").glob("*.woff2")):
            pages[Path(f"exp/fonts/{font.name}")] = font.read_bytes()
    written = []
    for rel, content in sorted(pages.items()):
        target = out / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            target.write_bytes(content)
        else:
            target.write_text(content, encoding="utf-8", newline="\n")
        written.append(rel)
    return written


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, default=ROOT / "_site", help="output directory")
    args = parser.parse_args()
    try:
        written = build(args.out)
    except BuildError as e:
        print(f"build.py: {e}", file=sys.stderr)
        return 1
    for rel in written:
        print(rel.as_posix())
    return 0


if __name__ == "__main__":
    sys.exit(main())
