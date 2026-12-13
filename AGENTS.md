# Agent instructions: ∫⠶arc⠶exp

This repo is the public source of [arc.spin.systems/exp](https://arc.spin.systems/exp/).
The site is its HTML rendering, produced by `build.py` and served by GitLab Pages from
`appendens/appendens.gitlab.io`. Nothing is served from GitHub except the images, which
pages link by raw URL.

## Adding a post

Commit to `master`, in one commit named `Add <slug>`:

- `YYYY/MM/<slug>.md`: front matter `title`, `authors` (list), `year`, `url`, `posted` (now, YYYY-MM-DD HH:MM in UTC; posts are listed newest first by it, so the time keeps same-day posts in the order they went up), `tw`, `bsky`
  (leave blank if unknown; strip tracking parameters from every URL), then the abstract
  image, the 📄 line, and the thread verbatim, one paragraph per post, each at most 280
  characters as Twitter counts them (a URL 23; maths symbols, subscripts and most non-Latin
  characters 2), which the build checks. Each figure sits at
  its position in the thread as `![alt](../../assets/<slug>/fig_NN.png)` with the full
  Bluesky alt text as alt, repeated beneath as the `*caption*`. Alt text keeps its line breaks and
  blank lines (the image ends at the first line ending in `](path)`, the caption at its closing
  `*`). The abstract image's alt is its description sentence, a blank line, then the abstract
  page transcribed as typeset: its lines and paragraphs as lines and blank lines, maths in
  Unicode, no punctuation added, email addresses left out.
- `assets/<slug>/abstract.png` and `fig_NN.png`: figures in thread order, zero-padded to the
  digit count of the post's figure total, minimum 2 (`fig_01`, `fig_001`).
- `assets/<slug>/README.md`: the post title linking to `../../YYYY/MM/<slug>.md` and to its
  live page, then a table of every file in the folder: filename | first sentence of its alt.

- `YYYY/MM/<slug>.katex.md`: the same post for the site, with the maths in KaTeX: `\(...\)`
  inline, `\[...\]` displayed (a bare `$` stays text). No front matter. Block for block the same
  as the Unicode post: one paragraph per tweet, and each figure's image line repeated exactly
  (its alt stays the Unicode alt text), with the caption line beneath in KaTeX. The page is
  built from this file when it exists; the Unicode post stays the verbatim record of the thread.

- `YYYY/MM/<slug>.prolegomenon.md` (optional): a short passage shown before the thread, giving the
  background and the reason to care that a reader brings when they meet the paper in their own work.
  Plain paragraphs, no front matter, no tweet limit; a paragraph may open with a `^ gist` line (its
  margin note), one starting `❧ ` is a gloss, and `{{word}}` sets one word in blackletter. With
  maths, `<slug>.prolegomenon.katex.md` is its KaTeX twin, block for block the same, swapped by the
  page's toggle. Write it with the `prolegomenon` skill in `.claude/skills/`: the reader's
  questions order it, and none of them appears in it. Its look is in `ornament.css`, shared by every post, and its fonts are in `fonts/` (SIL OFL).

- Shoulder notes: in the thread (both files, identically), a block of one line `^ gist` stands
  in the margin beside the posts that follow it, up to the next note, grouping them into a
  section; it is not a post and has no tweet limit. Use one per stage of the thread (definitions,
  example, theorem, proof, consequence), usually three to six, never one per post. Write them
  with the `prolegomenon` skill, like the prolegomenon's margin notes.

The 📄 line is `📄 {authors} ({year}) {title} {url}`, authors by surname: `A`, `A & B`, or
`A et al.` (first name and middle initials dropped). A line written by hand takes precedence.

Then add the post to the table in `README.md`. The `check` workflow must pass.

## Publishing to arc (GitLab)

1. `python3 test_build.py && python3 build.py` writes `_site/exp/`. Pages with maths load the
   pinned KaTeX (`KATEX_VERSION` in `build.py`) and `katex.js` to typeset it; with node and that
   katex on `NODE_PATH`, the tests also parse every formula, as the check workflow does. It fails, rather than
   guessing, on anything malformed; fix the post, not the generator, unless the post is right.
2. The Pages job in `appendens/appendens.gitlab.io` builds exp itself from a pinned commit of
   this repository and refuses to deploy unless the build matches the pinned digest. To publish,
   set `EXP_COMMIT` to the master commit and `EXP_DIGEST` to
   `(cd _site && LC_ALL=C find . -type f -print0 | sort -z | xargs -0 sha256sum) | sha256sum`
   in its `.gitlab-ci.yml` on both `www` (the deploy) and `master` (quill's source, `[skip ci]`),
   with the message `Publish exp/<slug>`. No built pages are copied by hand.
3. Check `https://arc.spin.systems/exp/YYYY/MM/<slug>/` loads with its images.

## Rules

- Commits are by Louis Maddox, with no AI attribution in messages, trailers or PR text
  (enforced by `no-ai-attribution`).
- Use the vocabulary as written: `tw` for Twitter, `bsky` for Bluesky.
- `build.py` is standard library only and deterministic: no timestamps, no network, sorted
  output. Keep it that way.
