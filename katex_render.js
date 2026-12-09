// Parses the posts' maths with the pinned KaTeX, so the check workflow catches bad TeX before
// a page is published (the pages themselves typeset it in the browser, katex.js). Reads
// [[tex, display], ...] as JSON on stdin and writes {"version": "...", "html": [...]} to
// stdout. TeX that KaTeX cannot parse is fatal: the formula and KaTeX's message go to stderr
// and the exit code is 1.
//
// Needs the katex package resolvable by require(), for example with NODE_PATH pointing at a
// node_modules that has it.
"use strict";

let katex;
try {
  katex = require("katex");
} catch (_) {
  process.stderr.write("katex_render.js: the katex package is not installed (set NODE_PATH)\n");
  process.exit(1);
}

let input = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => (input += chunk));
process.stdin.on("end", () => {
  const items = JSON.parse(input);
  const html = [];
  for (const [tex, display] of items) {
    try {
      html.push(katex.renderToString(tex, { displayMode: display, throwOnError: true }));
    } catch (e) {
      process.stderr.write(`katex_render.js: ${display ? "\\[" : "\\("}${tex}${display ? "\\]" : "\\)"}: ${e.message}\n`);
      process.exit(1);
    }
  }
  process.stdout.write(JSON.stringify({ version: katex.version, html }));
});
