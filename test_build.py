"""Tests for build.py: python3 test_build.py"""

import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import build

KATEX = (
    shutil.which("node") is not None
    and subprocess.run(["node", "-e", "require('katex')"], capture_output=True).returncode == 0
)

POST = """---
title: "A Paper"
authors:
  - Ada Lovelace
  - Alan Turing
year: 2026
url: https://arxiv.org/abs/0000.00000
tw: https://x.com/appendens/status/1
bsky:
---

![Abstract alt.](../../assets/a-paper/abstract.png)
*Abstract alt.*

📄 Lovelace & Turing (2026) A Paper https://arxiv.org/abs/0000.00000

Some *emphasis*, **strength**, `code` and a [link](https://example.org).
"""


class BuildTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.root = self.tmp / "repo"
        (self.root / "2026" / "12").mkdir(parents=True)
        (self.root / "assets" / "a-paper").mkdir(parents=True)
        (self.root / "assets" / "a-paper" / "README.md").write_text("# A Paper\n")
        (self.root / "assets" / "a-paper" / "abstract.png").write_bytes(b"\x89PNG")
        (self.root / "announce.js").write_text("// announce\n")
        (self.root / "katex.js").write_text("// katex\n")
        (self.root / "layout.js").write_text("// layout\n")
        (self.root / "copy.js").write_text("// copy\n")
        (self.root / "ornament.css").write_text("/* ornament */\n")
        (self.root / "icons").mkdir()
        for k in build.THREAD_ICONS:
            (self.root / "icons" / f"{k}.svg").write_text(f"<svg><title>{k}</title></svg>")
        (self.root / "icons" / "markdown.svg").write_text('<svg><path d="M0 0h24"/></svg>')
        self.write(POST)
        self.saved_root, build.ROOT = build.ROOT, self.root

    def tearDown(self):
        build.ROOT = self.saved_root
        shutil.rmtree(self.tmp)

    def write(self, text, name="a-paper"):
        (self.root / "2026" / "12" / f"{name}.md").write_text(text)

    def page(self):
        build.build(self.tmp / "out")
        return (self.tmp / "out/exp/2026/12/a-paper/index.html").read_text()

    def assertFails(self, text, message):
        self.write(text)
        with self.assertRaisesRegex(build.BuildError, message):
            build.build(self.tmp / "out")

    def test_renders_post(self):
        page = self.page()
        self.assertIn("<h1 id=\"article-title\">A Paper</h1>", page)
        self.assertIn("Ada Lovelace &amp; Alan Turing (2026)", page)
        self.assertIn(build.RAW + "assets/a-paper/abstract.png", page)
        self.assertIn("<figcaption>Abstract alt.</figcaption>", page)
        self.assertIn('<a href="https://arxiv.org/abs/0000.00000">https://arxiv.org/abs/0000.00000</a>', page)
        self.assertIn("<em>emphasis</em>", page)
        self.assertIn("<strong>strength</strong>", page)
        self.assertIn("<code>code</code>", page)
        self.assertIn('<a href="https://example.org">link</a>', page)
        self.assertIn('src="/exp/icons/tw.svg" alt="Twitter thread"', page)
        self.assertNotIn("bsky.svg", page)  # blank in front matter: no link
        self.assertNotIn(">paper</a>", page)  # the globe links the paper
        self.assertIn('id="article-link"', page)

    def test_no_thread_links(self):
        self.write(POST.replace("tw: https://x.com/appendens/status/1\n", "tw:\n"))
        page = self.page()
        self.assertNotIn('class="thread-icon"', page)
        self.assertIn('class="announce"', page)  # the loudhailer stays

    def test_announce(self):
        line = (
            'data-announce="📄 Lovelace &amp; Turing (2026) A Paper https://arxiv.org/abs/0000.00000'
            '&#10;&#10;∫⠶arc⠶exp ⇴ https://arc.spin.systems/exp/2026/12/a-paper/"'
        )
        page = self.page()
        self.assertIn(line, page)
        self.assertIn(" hidden>", page)  # shown only by the script
        self.assertIn(f'<script src="/exp/announce.js?v={build.SCRIPTS["announce.js"]}" defer></script>', page)
        self.assertRegex(build.SCRIPTS["announce.js"], r"^[0-9a-f]{10}$")
        index = (self.tmp / "out/exp/index.html").read_text()
        self.assertIn(line, index)
        self.assertEqual((self.tmp / "out/exp/announce.js").read_text(), "// announce\n")

    def test_index_lists_posts_newest_first(self):
        (self.root / "2027" / "01").mkdir(parents=True)
        (self.root / "assets" / "b-paper").mkdir()
        (self.root / "assets" / "b-paper" / "README.md").write_text("# B\n")
        (self.root / "2027" / "01" / "b-paper.md").write_text(
            POST.replace("A Paper", "B Paper").replace("![Abstract alt.](../../assets/a-paper/abstract.png)\n*Abstract alt.*\n", "")
        )
        build.build(self.tmp / "out")
        index = (self.tmp / "out/exp/index.html").read_text()
        self.assertLess(index.index("B Paper"), index.index("A Paper"))

    def test_same_day_posts_ordered_by_time(self):
        (self.root / "assets" / "b-paper").mkdir()
        (self.root / "assets" / "b-paper" / "README.md").write_text("# B\n")
        self.write(POST.replace("bsky:\n", "bsky:\nposted: 2026-12-05 20:00\n"))
        self.write(
            POST.replace("A Paper", "B Paper")
            .replace("bsky:\n", "bsky:\nposted: 2026-12-05 09:00\n")
            .replace("![Abstract alt.](../../assets/a-paper/abstract.png)\n*Abstract alt.*\n", ""),
            "b-paper",
        )
        build.build(self.tmp / "out")
        index = (self.tmp / "out/exp/index.html").read_text()
        self.assertLess(index.index("A Paper"), index.index("B Paper"))

    def test_posted_must_be_a_date_and_time(self):
        self.assertFails(POST.replace("bsky:\n", "bsky:\nposted: 2026-12-05 25:00\n"), "posted must be")
        self.assertFails(POST.replace("bsky:\n", "bsky:\nposted: 2026-11-30 10:00\n"), "posted must be")

    def test_alt_text_keeps_line_breaks(self):
        alt = "Title and abstract of A Paper.\n\nA Paper.\nAda Lovelace.\n\nAbstract."
        self.write(
            POST.replace(
                "![Abstract alt.](../../assets/a-paper/abstract.png)\n*Abstract alt.*\n",
                f"![{alt}](../../assets/a-paper/abstract.png)\n*{alt}*\n",
            )
        )
        page = self.page()
        self.assertIn('alt="Title and abstract of A Paper.&#10;&#10;A Paper.&#10;Ada Lovelace.&#10;&#10;Abstract."', page)
        self.assertIn("<figcaption>Title and abstract of A Paper.<br><br>A Paper.<br>Ada Lovelace.<br><br>Abstract.</figcaption>", page)
        self.assertIn('<a class="post-n" href="#post-1">1/2</a>', page)  # still one figure, in the lead

    def test_posts_fit_a_tweet_as_twitter_counts(self):
        self.assertEqual(build.tweet_length("a" * 280), 280)
        self.assertEqual(build.tweet_length("x₁ ∪ y"), 8)  # subscripts and ∪ count 2
        self.assertEqual(build.tweet_length("see https://example.org/a/very/long/path ok"), 4 + 23 + 3)
        self.assertFails(POST.replace("Some *emphasis*", "∪" * 141), "as Twitter counts them")

    def test_writing_mode_button(self):
        page = self.page()
        self.assertIn('id="write-mode" aria-pressed="false"', page)
        self.assertIn('class="announce-icon feather-icon"', page)

    def test_markdown_published_for_readers_and_models(self):
        page = self.page()
        self.assertIn('<link rel="alternate" type="text/markdown" href="index.md"', page)
        self.assertIn("For language models and other readers", page)
        self.assertIn('Source: <a href="https://github.com/appendens/exp/blob/master/2026/12/a-paper.md">GitHub</a>', page)
        md = (self.tmp / "out/exp/2026/12/a-paper/index.md").read_text()
        self.assertTrue(md.startswith("# A Paper\n\nAda Lovelace & Alan Turing (2026)\n"))
        self.assertIn("Page: https://arc.spin.systems/exp/2026/12/a-paper/", md)
        llms = (self.tmp / "out/exp/llms.txt").read_text()
        self.assertIn("- [A Paper](https://arc.spin.systems/exp/2026/12/a-paper/index.md): Ada Lovelace & Alan Turing (2026)", llms)

    def prolegomenon(self, text):
        (self.root / "2026" / "12" / "a-paper.prolegomenon.md").write_text(text)

    def test_prolegomenon_before_the_thread(self):
        self.prolegomenon(
            "^ the object\nA *monoid* of maps,\nclosed under composition.\n\n"
            "❧ **A gloss** in a second voice.\n\nNo margin here.\n"
        )
        page = self.page()
        self.assertLess(page.index('id="prolegomenon"'), page.index('id="article-content"'))
        self.assertIn('<h3 class="pro-title">Prolegomenon</h3>', page)
        self.assertIn(
            '<div class="pro"><p class="margin">the object</p>'
            "<p>A <em>monoid</em> of maps, closed under composition.</p></div>",
            page,
        )
        self.assertIn('<aside class="gloss"><p><strong>A gloss</strong> in a second voice.</p></aside>', page)
        self.assertIn('<div class="pro"><p>No margin here.</p></div>', page)
        md = (self.tmp / "out/exp/2026/12/a-paper/index.md").read_text()
        self.assertIn("A *monoid* of maps, closed under composition.\n\n❧ **A gloss**", md)
        self.assertNotIn("the object", md)  # margin notes are summaries, not text
        self.assertIn("No margin here.\n\n❦\n\n", md)
        self.assertNotIn("monoid", page.split('id="markdown-unicode"')[1])  # the copy stays the thread

    def test_prolegomenon_katex_twin(self):
        self.prolegomenon("^ rank\nIts least rank r.\n\nNo maths here.\n")
        (self.root / "2026" / "12" / "a-paper.prolegomenon.katex.md").write_text(
            "^ rank\nIts least rank \\(r\\).\n\nNo maths here.\n"
        )
        page = self.page()
        self.assertIn(
            '<div class="pro maths-katex"><p class="margin">rank</p><p>Its least rank <span class="math">\\(r\\)</span>.</p></div>',
            page,
        )
        self.assertIn('<div class="pro maths-unicode" hidden><p class="margin">rank</p><p>Its least rank r.</p></div>', page)
        self.assertEqual(page.count("No maths here."), 1)  # blocks that agree are written once
        self.assertIn('class="maths-toggle"', page)  # the KaTeX toggle appears for the passage's maths
        katex_md = (self.tmp / "out/exp/2026/12/a-paper/index.katex.md").read_text()
        self.assertIn("Its least rank \\(r\\).", katex_md)
        (self.root / "2026" / "12" / "a-paper.prolegomenon.katex.md").write_text("Its least rank \\(r\\).\n")
        with self.assertRaisesRegex(build.BuildError, "block for block"):
            build.build(self.tmp / "out")

    def test_prolegomenon_blackletter_and_fonts(self):
        self.prolegomenon("Maps that are allowed to {{forget}}.\n")
        (self.root / "fonts").mkdir()
        (self.root / "fonts" / "x.woff2").write_bytes(b"wOF2")
        page = self.page()
        self.assertIn('allowed to <span class="black">forget</span>.', page)
        self.assertEqual((self.tmp / "out/exp/fonts/x.woff2").read_bytes(), b"wOF2")
        md = (self.tmp / "out/exp/2026/12/a-paper/index.md").read_text()
        self.assertIn("Maps that are allowed to forget.", md)

    def test_no_prolegomenon_no_section(self):
        page = self.page()
        self.assertNotIn('id="prolegomenon"', page)
        self.assertNotIn("ornament.css", page)

    def test_prolegomenon_stylesheet(self):
        self.prolegomenon("Text.\n")
        page = self.page()
        css = build.SCRIPTS["ornament.css"]
        self.assertIn(f'<link rel="stylesheet" href="/exp/ornament.css?v={css}" type="text/css">', page)
        self.assertNotIn("#prolegomenon {", page)
        self.assertEqual((self.tmp / "out/exp/ornament.css").read_text(), "/* ornament */\n")

    def test_shoulder_notes(self):
        thread = POST + "\n^ the setting\n\nOne.\n\nTwo.\n\n^ the result\n\nThree.\n"
        self.write(thread)
        page = self.page()
        self.assertIn('<div class="section">\n        <p class="shoulder" role="note">the setting</p>\n        <div class="post" id="post-3">', page)
        self.assertIn('id="post-4"', page)
        self.assertIn('<p class="shoulder" role="note">the result</p>\n        <div class="post" id="post-5">', page)
        self.assertIn("5/5", page)  # notes are not posts
        self.assertIn('href="/exp/ornament.css?v=', page)
        md = (self.tmp / "out/exp/2026/12/a-paper/index.md").read_text()
        self.assertIn("### the setting\n\nOne.", md)
        self.assertNotIn("^ ", md)

    def test_shoulder_note_errors(self):
        self.assertFails(POST + "\n^ dangling\n", "stands beside no post")
        self.assertFails(POST + "\n^ one\n\n^ two\n\nText.\n", "two shoulder notes in a row")
        self.assertFails(POST + "\n^ two\nlines\n\nText.\n", "a shoulder note is one line")

    def test_prolegomenon_markup_errors(self):
        self.prolegomenon("^ dangling\n")
        with self.assertRaisesRegex(build.BuildError, "has no paragraph after it"):
            build.build(self.tmp / "out")
        self.prolegomenon("## Why this matters\n\nText.\n")
        with self.assertRaisesRegex(build.BuildError, "no headings or lists"):
            build.build(self.tmp / "out")

    def test_deterministic(self):
        self.assertEqual(self.page(), self.page())

    def test_escapes_html(self):
        self.write(POST.replace("Some *emphasis*", "x < y & <script>"))
        page = self.page()
        self.assertIn("x &lt; y &amp; &lt;script&gt;", page)
        self.assertNotIn("<script>", page.split("</article>")[0])

    def test_missing_image(self):
        self.assertFails(POST.replace("abstract.png", "nope.png"), "does not exist")

    def test_missing_asset_readme(self):
        (self.root / "assets" / "a-paper" / "README.md").unlink()
        with self.assertRaisesRegex(build.BuildError, "README.md is missing"):
            build.build(self.tmp / "out")

    def test_missing_front_matter_key(self):
        self.assertFails(POST.replace("year: 2026\n", ""), "missing 'year'")

    def test_unknown_front_matter_key(self):
        self.assertFails(POST.replace("bsky:\n", "bsky:\nx:\n"), "unknown front matter")

    def test_unsupported_syntax(self):
        self.assertFails(POST + "\n> quoted\n", "block quotes")
        self.assertFails(POST + "\n| a | b |\n", "tables")
        self.assertFails(POST + "\n1. one\n", "numbered lists")

    def test_image_must_be_own_block(self):
        self.assertFails(POST + "\ntext\n![a](../../assets/a-paper/abstract.png)\n", "own block")

    def test_icons_are_copied(self):
        build.build(self.tmp / "out")
        self.assertEqual((self.tmp / "out/exp/icons/tw.svg").read_text(), "<svg><title>tw</title></svg>")

    def test_missing_icon(self):
        (self.root / "icons" / "bsky.svg").unlink()
        with self.assertRaisesRegex(build.BuildError, "icons/bsky.svg is missing"):
            build.build(self.tmp / "out")

    def twin(self, text):
        (self.root / "2026" / "12" / "a-paper.katex.md").write_text(text)

    TWIN_BODY = POST.split("---\n", 2)[2].replace(
        "Some *emphasis*", r"Some \(O(r \log^4 n)\) and \[\Phi^{-1}\] in mississippi$ *emphasis*"
    )

    def test_twin_must_match_blocks(self):
        self.twin(self.TWIN_BODY + "\nAn extra paragraph.\n")
        with self.assertRaisesRegex(build.BuildError, "blocks, but"):
            build.build(self.tmp / "out")

    def test_twin_must_repeat_image_lines(self):
        self.twin(self.TWIN_BODY.replace("![Abstract alt.]", r"![Abstract \(x\).]"))
        with self.assertRaisesRegex(build.BuildError, "image line exactly"):
            build.build(self.tmp / "out")

    def test_twin_has_no_front_matter(self):
        self.twin(POST)
        with self.assertRaisesRegex(build.BuildError, "no front matter here"):
            build.build(self.tmp / "out")

    def test_twin_without_post(self):
        (self.root / "2026" / "12" / "other.katex.md").write_text("Text.\n")
        with self.assertRaisesRegex(build.BuildError, "no post beside it"):
            build.build(self.tmp / "out")

    def test_no_maths_no_katex(self):
        page = self.page()
        self.assertNotIn("katex", page)

    def test_twin_marks_maths(self):
        self.twin(self.TWIN_BODY)
        page = self.page()
        self.assertIn(build.KATEX_CSS, page)
        self.assertIn(f'<script src="{build.KATEX_JS}" defer></script>', page)
        self.assertIn(f'<script src="/exp/katex.js?v={build.SCRIPTS["katex.js"]}" defer></script>', page)
        self.assertIn(r'<span class="math">\(O(r \log^4 n)\)</span>', page)
        self.assertIn(r'<span class="math">\[\Phi^{-1}\]</span>', page)
        self.assertIn("in mississippi$ <em>", page)  # a dollar outside \( \) stays text
        self.assertIn('alt="Abstract alt."', page)  # alt text stays plain
        self.assertNotIn("katex", (self.tmp / "out/exp/index.html").read_text().split("</head>")[0])
        self.assertTrue((self.tmp / "out/exp/katex.js").is_file())

    def test_markdown_button(self):
        page = self.page()
        self.assertIn('id="copy-markdown" data-announce-source="markdown-unicode"', page)
        self.assertIn('<path d="M0 0h24"/>', page)
        self.assertNotIn('class="maths-toggle"', page)  # no maths, no toggle
        self.assertNotIn('id="markdown-katex"', page)
        text = page.split('<textarea id="markdown-unicode" hidden readonly>\n')[1].split("</textarea>")[0]
        self.assertTrue(text.startswith(f"![Abstract alt.]({build.RAW}assets/a-paper/abstract.png)\n"))
        self.assertNotIn("title:", text)  # front matter stays out
        self.assertTrue(text.endswith("[link](https://example.org).\n"))

    def test_markdown_text_is_escaped(self):
        self.write(POST.replace("Some *emphasis*", "x < y & </textarea><script>"))
        page = self.page()
        self.assertIn("x &lt; y &amp; &lt;/textarea&gt;&lt;script&gt;, **strength**", page)

    def test_missing_markdown_icon(self):
        (self.root / "icons" / "markdown.svg").unlink()
        with self.assertRaisesRegex(build.BuildError, "icons/markdown.svg is missing"):
            build.build(self.tmp / "out")

    def test_twin_toggle(self):
        self.twin(self.TWIN_BODY)
        page = self.page()
        content = page.split('<section id="article-content">')[1].split("</section>")[0]
        self.assertIn(build.TOGGLE, page)
        self.assertIn('data-announce-source="markdown-katex"', page)
        # blocks that differ come twice, the Unicode one hidden; the rest once
        self.assertIn('<p class="maths-katex">Some <span class="math">', content)
        self.assertIn('<p class="maths-unicode" hidden>Some <em>emphasis</em>', content)
        self.assertEqual(content.count("📄"), 1)
        self.assertEqual(content.count("<figure>"), 1)
        katex = page.split('<textarea id="markdown-katex" hidden readonly>\n')[1].split("</textarea>")[0]
        unicode = page.split('<textarea id="markdown-unicode" hidden readonly>\n')[1].split("</textarea>")[0]
        self.assertIn(r"Some \(O(r \log^4 n)\)", katex)
        self.assertIn("Some *emphasis*", unicode)
        self.assertIn(build.RAW + "assets/a-paper/abstract.png", katex)

    def test_twin_figure_swaps_caption_only(self):
        self.twin(self.TWIN_BODY.replace("*Abstract alt.*", r"*Abstract \(x\).*"))
        content = self.page().split('<section id="article-content">')[1].split("</section>")[0]
        self.assertEqual(content.count("<img "), 1)
        self.assertIn(
            '<figcaption class="maths-katex">Abstract <span class="math">\\(x\\)</span>.</figcaption>\n'
            '          <figcaption class="maths-unicode" hidden>Abstract alt.</figcaption>',
            content,
        )

    def test_layout(self):
        """The lead (abstract figure, 📄 line as its citation), then one numbered unit per post."""
        self.write(POST + "\nA second post.\n\n![Fig.](../../assets/a-paper/abstract.png)\n*Fig.*\n")
        content = self.page().split('<section id="article-content">')[1].split("</section>")[0]
        lead, *posts = content.split('<div class="post"')
        self.assertIn("<figure>", lead)
        self.assertIn('<p class="citation">📄 Lovelace', lead)
        self.assertEqual(len(posts), 2)
        self.assertIn(' id="post-2">\n        <a class="post-n" href="#post-2">2/3</a>', '<div class="post"' + posts[0])
        self.assertIn("<p>Some <em>emphasis</em>", posts[0])
        self.assertIn("<p>A second post.</p>", posts[1])
        self.assertIn("<figure>", posts[1])  # a figure belongs to the post before it
        self.assertIn('href="#post-3">3/3</a>', posts[1])

    def test_layout_twin_citation(self):
        self.twin(self.TWIN_BODY.replace("📄 Lovelace", r"📄 \(x\) Lovelace"))
        lead = self.page().split('<div class="lead post" id="post-1">')[1].split("</div>")[0]
        self.assertIn('<p class="citation maths-katex">📄 <span class="math">', lead)
        self.assertIn('<p class="citation maths-unicode" hidden>📄 Lovelace', lead)

    def test_maths_is_escaped(self):
        self.twin(self.TWIN_BODY.replace(r"\(O(r \log^4 n)\)", r"\(a < b\)"))
        self.assertIn(r'<span class="math">\(a &lt; b\)</span>', self.page())

    @unittest.skipUnless(KATEX, "node and katex are needed to parse maths")
    def test_repo_maths_parses(self):
        """Every formula in this repo's posts parses with the pinned KaTeX."""
        build.ROOT = self.saved_root
        items = sorted({item for p in build.load_posts() for item in p.math})
        proc = subprocess.run(
            ["node", str(self.saved_root / "katex_render.js")],
            input=json.dumps(items), capture_output=True, text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(json.loads(proc.stdout)["version"], build.KATEX_VERSION)

    @unittest.skipUnless(KATEX, "node and katex are needed to parse maths")
    def test_bad_tex_is_caught(self):
        proc = subprocess.run(
            ["node", str(self.saved_root / "katex_render.js")],
            input=json.dumps([[r"\frac{", False]]), capture_output=True, text=True,
        )
        self.assertEqual(proc.returncode, 1)
        self.assertIn("katex_render.js", proc.stderr)

    def test_bad_post_path(self):
        self.write(POST, name="Bad_Name")
        with self.assertRaisesRegex(build.BuildError, "post paths"):
            build.build(self.tmp / "out")


if __name__ == "__main__":
    unittest.main()
