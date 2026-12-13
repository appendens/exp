---
name: link-and-gloss
description: Use when a post would leave a reader starting in the middle - jargon in the abstract, no sense of why the paper exists. It adds the prolegomenon (a short passage before the thread), its margin notes and fleuron glosses, and links each outside work at first mention.
---

# Link and gloss: no reader starts in the middle

Adapted from mibz2's skill of the same name. An exp post meets the reader out of context: they
open a paper's abstract and are at once among orbitals, primitivity and projective covers, with
no idea why anyone wanted them. Someone who reads a paper in the course of their own work brings
two things the post can't assume: the background the paper presupposes, and a reason to care.
The **prolegomenon** supplies both, before the thread, in prose written to the register skill.

## The prolegomenon

`YYYY/MM/<slug>.prolegomenon.md` beside the post: no front matter, plain Markdown paragraphs,
Unicode maths. If it has maths, `<slug>.prolegomenon.katex.md` is its KaTeX twin, block for block
the same (margin notes included), and the page's KaTeX toggle swaps the two as it does the thread.
It renders under the heading "Prolegomenon" in a tinted block before the thread, and is included
in the post's Markdown for readers and models. About 300 to 500 words, usually four paragraphs,
in roughly this order of the reader's unspoken questions (which never appear in the text):
1. what kind of object the paper studies, with the standard example;
2. what was already known, and what breaks or is missing in this setting;
3. the idea the paper turns on;
4. why someone would come to it: the route a working reader arrives by, stated generally unless
   there is a direct, honest link to a project of ours.

Every term of the abstract is defined where the passage first needs it, never gathered into a
closing paragraph of definitions.

## Margin notes

A paragraph may start with a line `^ ` and a few words: its gist, an abstractive summary. It
renders beside the paragraph on a wide screen and as a small note above it on a phone. Two to
five words, lower case, no full stop ("rank and the minimal ideal"). The paragraph must read
the same without it.

## Glosses

A paragraph that starts with `❧ ` is a gloss: an aside in a second voice, set in italic beside
the flow, for context the argument doesn't need (a person, the origin of a name, a classical
result). Open with the term in bold. Two to five sentences, skippable, at most two or three in a
prolegomenon. The editor's voice may be a little old-fashioned, but every sentence states a plain
fact with a source.

## Links

- Link every named outside work or result at first mention: the paper, a standard reference, or
  a reference article (Wikipedia is fine for a classical result).
- Open the link before using it, and make the prose match what it says.
- A gloss doesn't replace the link.

## Check

- [ ] The register skill's checks pass.
- [ ] Each of the reader's questions is answered, and none is stated.
- [ ] Every term in the abstract is defined, glossed or linked by the end of the prolegomenon.
- [ ] Each margin note is a summary, and each gloss is skippable.
- [ ] Every link has been opened and matches the prose.
- [ ] `python3 test_build.py && python3 build.py` pass, and the page reads well at phone width.
