---
name: prolegomenon
description: Use when writing or revising the prolegomenon of an exp post, the short passage before a thread that gives a reader the background and the reason to care that they would bring to the paper from their own work. Sets its form, register and ornament.
---

# The prolegomenon

An exp post meets its reader out of context. They open a paper's abstract and are at once among
orbitals, primitivity and projective covers, with no idea why anyone wanted them. Someone who
reads a paper in the course of their own work brings two things the post can't assume: the
background the paper presupposes, and a reason to care. The prolegomenon supplies both, before
the thread.

This is exp's own writing project. It draws on mibz2's blog skills (register, link-and-gloss and
the ornament section of write-blog-post) and on Louis's critiques of the first drafts here
(13 December 2026), but it answers to this site.

## What it says, and in what order

About 300 to 500 words, usually four paragraphs, ordered by the questions a newcomer carries:
what kind of object this is, with the standard example; what was already known and what breaks
or is missing here; the idea the paper turns on; and the route by which a working reader would
come to it, stated generally unless there is a direct, honest link to a project of ours. Every
term of the abstract is defined where the passage first needs it.

## How it is written

**Classic style** (Thomas and Turner, *Clear and Simple as the Truth*): writer and reader are
equals in conversation; the writer has already understood the subject and shows it, so the prose
is a window onto the mathematics rather than a display of its own scaffolding.

**The questions order the passage and never appear in it.** You don't meet someone and say
"here's what my name is: I'm Louis"; you say "hi, I'm Louis, I'm a programmer". So:
- no question, question-shaped heading, bold lead-in or term list;
- no sentence that announces the next move or reports the passage's effect ("With these in hand
  the abstract reads plainly");
- no question folded into its answer: clefts and pseudo-clefts like "That is what a
  transformation monoid is", "How much a map forgets is measured by its rank", "which is what
  lets". Put the thing in the subject or name it in passing: "the maps of all words form the
  automaton's transformation monoid"; "a map's rank measures how much it forgets"; "so a worker
  can begin";
- no glossary, and no glossary in disguise: a closing paragraph defining the leftover terms one
  after another is the same list without bullets.

**Exact words, joined sentences.** Use the field's term and define it in apposition or a clause
at first use. Say how facts relate (*because*, *so*, *yet*, a subordinate clause): a run of
short clauses side by side leaves the relating to the reader (Christensen; Mike Caulfield's
"jamesian" skill). Let a long sentence carry the reasoning and a short one land it.

**Exact claims.** Everything comes from the paper, a work it cites, or a linked source. Link each
named outside work or result at first mention, and open the link before using it.

## The form

`YYYY/MM/<slug>.prolegomenon.md` beside the post: no front matter, plain paragraphs, Unicode
maths. With maths, `<slug>.prolegomenon.katex.md` is its KaTeX twin, block for block the same,
swapped by the page's KaTeX toggle. The page sets it under the heading "Prolegomenon" in a tinted
block styled by `ornament.css` (change the look there, for every post, never per post), and it
goes into the post's Markdown for readers and models.

- `^ gist` on a paragraph's first line is its **margin note**: two to five words, lower case,
  an abstractive summary set beside the paragraph (above it on a phone). The paragraph must read
  the same without it.
- A paragraph starting `❧ ` is a **gloss**: an aside beside the flow, in italic Garamond with its
  term in Cinzel capitals, for context the argument doesn't need (a person, a classical result,
  the origin of a name). Open with the term in bold; two to five sentences; skippable. The
  editor's voice may be a little old-fashioned, but every sentence states a plain fact.
- `{{word}}` sets one word in **blackletter**: the word a sentence turns on, for emphasis the
  plain text lacks. One word, never a phrase; at most one in a paragraph, and not in every
  paragraph. Emphasis by face, not by bold, keeps the page from reading as uniform type.

## Shoulder notes in the thread

The thread gets the same marginal summaries, one per section rather than one per post: a line
`^ gist` on its own before the first post of each stage of the argument (setting, example,
theorem, proof idea, consequence), repeated exactly in the KaTeX twin. A post is already short, so a
note on every post would only restate it; a note over a run of posts shows the thread's shape at a
glance, as a frame title does in a slide deck. Two to five words, lower case, abstractive, never a
question, and never "(cont.)": the hairline beside the run already shows where a section goes on.

## Check

- [ ] Each of the reader's questions is answered, and none is stated, folded into a cleft, or
      announced.
- [ ] Every term of the abstract is defined where first needed; there is no closing glossary.
- [ ] No run of three short, unjoined sentences.
- [ ] Every claim is in the paper, a work it cites, or a linked source, and every link has been
      opened.
- [ ] Margin notes are summaries; glosses are skippable; blackletter falls on single hinge words.
- [ ] The KaTeX twin matches block for block; `python3 test_build.py && python3 build.py` pass.
- [ ] Read aloud, it sounds like someone who knows the subject telling a peer about it.
