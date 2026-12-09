# Agent instructions: ∫⠶arc⠶exp

This repo is the public source of [arc.spin.systems/exp](https://arc.spin.systems/exp/).
The site is its HTML rendering, produced by `build.py` and served by GitLab Pages from
`appendens/appendens.gitlab.io`. Nothing is served from GitHub except the images, which
pages link by raw URL.

## Adding a post

Commit to `master`, in one commit named `Add <slug>`:

- `YYYY/MM/<slug>.md`: front matter `title`, `authors` (list), `year`, `url`, `tw`, `bsky`
  (leave blank if unknown; strip tracking parameters from every URL), then the abstract
  image, the 📄 line, and the thread verbatim, one paragraph per post. Each figure sits at
  its position in the thread as `![alt](../../assets/<slug>/fig_NN.png)` with the full
  Bluesky alt text as alt, repeated beneath as one `*caption*` line.
- `assets/<slug>/abstract.png` and `fig_NN.png`: figures in thread order, zero-padded to the
  digit count of the post's figure total, minimum 2 (`fig_01`, `fig_001`).
- `assets/<slug>/README.md`: the post title linking to `../../YYYY/MM/<slug>.md` and to its
  live page, then a table of every file in the folder: filename | first sentence of its alt.

The 📄 line is `📄 {authors} ({year}) {title} {url}`, authors by surname: `A`, `A & B`, or
`A et al.` (first name and middle initials dropped). A line written by hand takes precedence.

Then add the post to the table in `README.md`. The `check` workflow must pass.

## Publishing to arc (GitLab)

1. `python3 test_build.py && python3 build.py` writes `_site/exp/`. It fails, rather than
   guessing, on anything malformed; fix the post, not the generator, unless the post is right.
2. Commit every file under `_site/exp/` to `appendens/appendens.gitlab.io` twice, with the
   same message `Publish exp/<slug>`:
   - branch `www`, under `site/exp/`: the Pages job deploys it on push;
   - branch `master`, under `static/exp/`: quill copies `static/` into `site/` on every
     rebuild, so without this the next rebuild would drop the pages.
   Include `exp/index.html` each time (it lists every post), and `exp/icons/` and
   `exp/announce.js` whenever they change.
3. Check `https://arc.spin.systems/exp/YYYY/MM/<slug>/` loads with its images.

## Rules

- Commits are by Louis Maddox, with no AI attribution in messages, trailers or PR text
  (enforced by `no-ai-attribution`).
- Use the vocabulary as written: `tw` for Twitter, `bsky` for Bluesky.
- `build.py` is standard library only and deterministic: no timestamps, no network, sorted
  output. Keep it that way.
