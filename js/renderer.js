/**
 * Safe Markdown + Math (KaTeX) + Syntax Highlighting Renderer.
 * Protects LaTeX blocks ($...$, $$...$$) from Markdown underscore mangling,
 * enhances code blocks with copy buttons, and works cleanly even offline.
 */
(function (global) {
  function escapeHtml(str) {
    return str
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  /**
   * Protect fenced/inline code first, then extract $$...$$ and $...$ math expressions
   * so Markdown doesn't convert underscores inside math into <em> tags.
   */
  function protectMathOutsideCode(markdown) {
    const codeTokens = [];
    let text = markdown.replace(/```[\s\S]*?```|`[^`\n]+`/g, (match) => {
      const idx = codeTokens.length;
      codeTokens.push(match);
      return `@@CODE_TOKEN_${idx}@@`;
    });

    const mathTokens = [];
    // Display math $$...$$
    text = text.replace(/\$\$([\s\S]+?)\$\$/g, (match) => {
      const idx = mathTokens.length;
      mathTokens.push(match);
      return `@@MATH_TOKEN_${idx}@@`;
    });

    // Inline math $...$ (avoid currency like $100 followed by space)
    text = text.replace(/\$(?!\s)([^\n$]+?)(?<!\s)\$/g, (match) => {
      const idx = mathTokens.length;
      mathTokens.push(match);
      return `@@MATH_TOKEN_${idx}@@`;
    });

    // Restore code tokens before running Markdown parser
    text = text.replace(/@@CODE_TOKEN_(\d+)@@/g, (_, idx) => codeTokens[Number(idx)]);
    return { protectedMarkdown: text, mathTokens };
  }

  function restoreMathInHtml(html, mathTokens) {
    return html.replace(/@@MATH_TOKEN_(\d+)@@/g, (_, idx) => {
      const rawMath = mathTokens[Number(idx)] || "";
      return escapeHtml(rawMath);
    });
  }

  /** Minimal zero-dependency fallback Markdown parser if CDN marked.js fails offline */
  function fallbackMarkdownToHtml(md) {
    const lines = md.replace(/\r\n/g, "\n").split("\n");
    const out = [];
    let inCode = false;
    let codeLang = "";
    let codeBuf = [];
    let inList = null; // "ul" or "ol"

    function closeList() {
      if (inList) {
        out.push(`</${inList}>`);
        inList = null;
      }
    }

    function inlineFmt(text) {
      let s = escapeHtml(text);
      s = s.replace(/`([^`]+)`/g, "<code>$1</code>");
      s = s.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
      s = s.replace(/\*([^*]+)\*/g, "<em>$1</em>");
      return s;
    }

    for (let i = 0; i < lines.length; i++) {
      const line = lines[i];
      if (line.trim().startsWith("```")) {
        closeList();
        if (!inCode) {
          inCode = true;
          codeLang = line.trim().slice(3).trim();
          codeBuf = [];
        } else {
          out.push(
            `<pre><code class="${codeLang ? "language-" + escapeHtml(codeLang) : ""}">${escapeHtml(
              codeBuf.join("\n")
            )}</code></pre>`
          );
          inCode = false;
          codeLang = "";
        }
        continue;
      }
      if (inCode) {
        codeBuf.push(line);
        continue;
      }

      const trimmed = line.trim();
      if (!trimmed) {
        closeList();
        continue;
      }
      if (trimmed === "---") {
        closeList();
        out.push("<hr />");
        continue;
      }

      const hMatch = trimmed.match(/^(#{1,4})\s+(.+)$/);
      if (hMatch) {
        closeList();
        const lvl = hMatch[1].length;
        out.push(`<h${lvl}>${inlineFmt(hMatch[2])}</h${lvl}>`);
        continue;
      }

      // Simple Markdown table support
      if (
        trimmed.startsWith("|") &&
        i + 1 < lines.length &&
        /^\|?[\s:|-]+\|/.test(lines[i + 1].trim())
      ) {
        closeList();
        const parseRow = (r) =>
          r
            .trim()
            .replace(/^\|/, "")
            .replace(/\|$/, "")
            .split("|")
            .map((c) => c.trim());
        const headers = parseRow(trimmed);
        i += 2; // skip header + separator
        let tbl = "<table><thead><tr>";
        for (const h of headers) tbl += `<th>${inlineFmt(h)}</th>`;
        tbl += "</tr></thead><tbody>";
        while (i < lines.length && lines[i].trim().startsWith("|")) {
          const cells = parseRow(lines[i]);
          tbl += "<tr>";
          for (const c of cells) tbl += `<td>${inlineFmt(c)}</td>`;
          tbl += "</tr>";
          i++;
        }
        i--;
        tbl += "</tbody></table>";
        out.push(tbl);
        continue;
      }

      const ulMatch = trimmed.match(/^[-*]\s+(.+)$/);
      if (ulMatch) {
        if (inList !== "ul") {
          closeList();
          inList = "ul";
          out.push("<ul>");
        }
        out.push(`<li>${inlineFmt(ulMatch[1])}</li>`);
        continue;
      }

      const olMatch = trimmed.match(/^\d+\.\s+(.+)$/);
      if (olMatch) {
        if (inList !== "ol") {
          closeList();
          inList = "ol";
          out.push("<ol>");
        }
        out.push(`<li>${inlineFmt(olMatch[1])}</li>`);
        continue;
      }

      closeList();
      if (trimmed.startsWith(">")) {
        out.push(`<blockquote><p>${inlineFmt(trimmed.slice(1).trim())}</p></blockquote>`);
      } else {
        out.push(`<p>${inlineFmt(trimmed)}</p>`);
      }
    }
    closeList();
    return out.join("\n");
  }

  function renderSolutionIntoElement(containerEl, markdownText) {
    const { protectedMarkdown, mathTokens } = protectMathOutsideCode(markdownText || "");
    let rawHtml = "";

    if (global.marked && typeof global.marked.parse === "function") {
      rawHtml = global.marked.parse(protectedMarkdown, {
        gfm: true,
        breaks: false,
      });
    } else {
      rawHtml = fallbackMarkdownToHtml(protectedMarkdown);
    }

    containerEl.innerHTML = restoreMathInHtml(rawHtml, mathTokens);

    // Wrap tables for horizontal mobile scrolling
    containerEl.querySelectorAll("table").forEach((tbl) => {
      if (!tbl.parentElement.classList.contains("table-scroll")) {
        const wrapper = document.createElement("div");
        wrapper.className = "table-scroll";
        tbl.parentNode.insertBefore(wrapper, tbl);
        wrapper.appendChild(tbl);
      }
    });

    // Enhance code blocks with Highlight.js & Copy button
    containerEl.querySelectorAll("pre").forEach((pre) => {
      const code = pre.querySelector("code");
      if (!code) return;

      const isAsciiDiagram =
        code.classList.contains("language-text") ||
        (!code.className && /[|+\\/\-]{3,}/.test(code.textContent || ""));
      if (isAsciiDiagram) {
        pre.classList.add("diagram-block");
      } else if (global.hljs && typeof global.hljs.highlightElement === "function") {
        try {
          global.hljs.highlightElement(code);
        } catch {
          // Ignore unknown language warnings
        }
      }

      const copyBtn = document.createElement("button");
      copyBtn.type = "button";
      copyBtn.className = "code-copy-btn no-print";
      copyBtn.textContent = "Copy";
      copyBtn.addEventListener("click", async () => {
        try {
          await navigator.clipboard.writeText(code.textContent || "");
          copyBtn.textContent = "Copied!";
          setTimeout(() => {
            copyBtn.textContent = "Copy";
          }, 1500);
        } catch {
          copyBtn.textContent = "Failed";
        }
      });
      pre.appendChild(copyBtn);
    });

    // Render KaTeX equations cleanly
    if (typeof global.renderMathInElement === "function") {
      try {
        global.renderMathInElement(containerEl, {
          delimiters: [
            { left: "$$", right: "$$", display: true },
            { left: "$", right: "$", display: false },
          ],
          throwOnError: false,
          ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code"],
        });
      } catch (err) {
        console.warn("KaTeX auto-render error:", err);
      }
    }
  }

  global.SolutionRenderer = {
    render: renderSolutionIntoElement,
    escapeHtml,
  };
})(window);
