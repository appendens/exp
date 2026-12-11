// Copy buttons: a small button appears at the top right of each post and each figure's
// description on hover (or focus), copies its text, and turns to a tick for a moment, as the
// copy buttons on code blocks do. It copies what is shown: with maths typeset, each formula as
// its TeX source in the post's \(...\) and \[...\] delimiters (as katex.js does for a
// selection); with the Unicode text shown, that text.
(() => {
  "use strict";
  const COPY =
    '<svg class="copy-icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false">' +
    '<rect x="8.5" y="8.5" width="11" height="11" rx="2"/><path d="M15.5 8.5V6a1.5 1.5 0 0 0-1.5-1.5H6A1.5 1.5 0 0 0 4.5 6v8A1.5 1.5 0 0 0 6 15.5h2.5"/></svg>' +
    '<svg class="copy-done" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';

  // the text of the shown elements, formulas as TeX
  const text = (elements) => {
    const box = document.createElement("div");
    box.style.cssText = "position: fixed; left: -99999px; top: 0; white-space: normal;";
    elements.forEach((el) => {
      const clone = el.cloneNode(true);
      clone.querySelectorAll(".copy-button").forEach((b) => b.remove());
      clone.querySelectorAll(".katex-html").forEach((k) => k.remove());
      clone.querySelectorAll(".katex-mathml").forEach((m) => {
        const tex = m.querySelector("annotation");
        const display = m.closest(".katex-display");
        m.replaceWith(display ? `\\[${tex.textContent}\\]` : `\\(${tex.textContent}\\)`);
      });
      const p = document.createElement("p");
      p.append(...clone.childNodes);
      box.appendChild(p);
    });
    document.body.appendChild(box);
    const out = box.innerText.replace(/\n{3,}/g, "\n\n").trim();
    box.remove();
    return out;
  };

  const shown = (els) => Array.from(els).filter((el) => !el.hidden);

  const write = async (value) => {
    try {
      await navigator.clipboard.writeText(value);
      return true;
    } catch (e) {
      const area = document.createElement("textarea");
      area.value = value;
      area.style.cssText = "position: fixed; left: -99999px; top: 0;";
      document.body.appendChild(area);
      area.select();
      const ok = document.execCommand && document.execCommand("copy");
      area.remove();
      return !!ok;
    }
  };

  const add = (host, label, source) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "copy-button";
    button.title = label;
    button.setAttribute("aria-label", label);
    button.innerHTML = COPY;
    let timer = 0;
    button.addEventListener("click", async (e) => {
      e.stopPropagation();
      if (!(await write(source()))) return;
      button.dataset.state = "copied";
      button.title = "Copied";
      clearTimeout(timer);
      timer = setTimeout(() => { delete button.dataset.state; button.title = label; }, 1600);
    });
    host.classList.add("copyable");
    host.appendChild(button);
  };

  const start = () => {
    document.querySelectorAll("#article-content .post").forEach((post) => {
      if (!post.querySelector(":scope > p")) return;
      add(post, "Copy this post's text", () => text(shown(post.querySelectorAll(":scope > p"))));
    });
    const citation = document.querySelector("#article-content .lead .citation");
    if (citation) add(citation, "Copy the citation", () => text([citation]));
    document.querySelectorAll("#article-content figure").forEach((fig) => {
      const caps = fig.querySelectorAll("figcaption");
      if (!caps.length) return;
      // one button per figure, on its description; it copies whichever description is shown
      const holder = document.createElement("div");
      holder.className = "copy-caption";
      caps[0].before(holder);
      caps.forEach((c) => holder.appendChild(c));
      add(holder, "Copy this description", () => text(shown(holder.querySelectorAll("figcaption"))));
    });
  };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
