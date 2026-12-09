// The loudhailer: copies a post's share line, "∫⠶arc⠶exp ⇴ <link>", which build.py writes
// into each button's data-announce. Buttons are hidden in the HTML and shown here, so a page
// without this script never shows a button that does nothing. A tick shows once the
// clipboard has the line; if the browser refuses, the line is shown selected in a small
// panel to copy by hand. Adapted from mibz2's announce.js.
(() => {
  "use strict";

  const LABEL = "Copy link";

  const copy = async (text) => {
    try {
      if (navigator.clipboard && window.isSecureContext) {
        await navigator.clipboard.writeText(text);
        return true;
      }
    } catch (_) {
      /* fall through to the older route */
    }
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.cssText = "position:fixed;top:0;left:0;width:1px;height:1px;opacity:0;";
    document.body.appendChild(ta);
    ta.select();
    let ok = false;
    try {
      ok = document.execCommand("copy") === true;
    } catch (_) {
      ok = false;
    }
    ta.remove();
    return ok;
  };

  const status = () => {
    let s = document.querySelector(".announce-status");
    if (!s) {
      s = document.createElement("div");
      s.className = "announce-status";
      s.setAttribute("role", "status");
      s.setAttribute("aria-live", "polite");
      document.body.appendChild(s);
    }
    return s;
  };

  const fallback = (text, from) => {
    const old = document.querySelector(".announce-fallback");
    if (old) old.remove();
    const panel = document.createElement("div");
    panel.className = "announce-fallback";
    panel.setAttribute("role", "dialog");
    panel.setAttribute("aria-label", "Link to copy");
    const note = document.createElement("p");
    note.textContent = "Copying was blocked. The link is selected: copy it from here.";
    const field = document.createElement("textarea");
    field.readOnly = true;
    field.rows = 2;
    field.value = text;
    field.setAttribute("aria-label", "Link");
    const close = document.createElement("button");
    close.type = "button";
    close.textContent = "Close";
    const done = () => {
      panel.remove();
      from.focus();
    };
    close.addEventListener("click", done);
    panel.addEventListener("keydown", (e) => {
      if (e.key === "Escape") {
        e.preventDefault();
        done();
      }
    });
    panel.append(note, field, close);
    document.body.appendChild(panel);
    field.focus();
    field.select();
  };

  document.querySelectorAll("button.announce[data-announce]").forEach((b) => {
    b.hidden = false;
    let timer = 0;
    b.addEventListener("click", async () => {
      const text = b.dataset.announce;
      delete b.dataset.state;
      if (await copy(text)) {
        b.dataset.state = "copied";
        b.title = "Copied";
        const s = status();
        s.textContent = "";
        s.textContent = "Copied link";
        clearTimeout(timer);
        timer = setTimeout(() => {
          delete b.dataset.state;
          b.title = LABEL;
        }, 1800);
      } else {
        fallback(text, b);
      }
    });
  });
})();
