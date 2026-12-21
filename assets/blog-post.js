/* ==========================================================================
   blog-post.js — 文章页渲染层
   post.html?id=modelstudy/rag  →  fetch Markdown → marked → DOMPurify →
   目录 / 代码高亮 / 复制 / 图片放大 / 上下篇 / 相关阅读
   ========================================================================== */

(() => {
  "use strict";

  const POSTS = Array.isArray(window.BLOG_POSTS) ? window.BLOG_POSTS : [];
  const body = document.querySelector("[data-post-body]");
  const titleEl = document.getElementById("post-title");
  const tocList = document.querySelector("[data-toc-list]");
  const tocPanel = document.querySelector("[data-toc]");
  const tocMarker = document.querySelector("[data-toc-marker]");

  const params = new URLSearchParams(window.location.search);
  const requestedId = params.get("id") || (POSTS[0] ? POSTS[0].id : "");
  const index = POSTS.findIndex((post) => post.id === requestedId);
  const post = index >= 0 ? POSTS[index] : null;

  const escapeHtml = (value) =>
    String(value == null ? "" : value).replace(/[&<>"']/g, (ch) => ({
      "&": "&amp;",
      "<": "&lt;",
      ">": "&gt;",
      '"': "&quot;",
      "'": "&#39;",
    })[ch]);

  const formatDate = (value) => {
    const parts = String(value || "").split("-");
    return parts.length === 3 ? `${parts[0]}.${parts[1]}.${parts[2]}` : String(value || "");
  };

  // data/posts.js 里的 file 是绝对路径 `/content/posts/...`。站点若部署在
  // GitHub Pages 项目页（子路径，如 /personal/），前导 `/` 会指向域名根导致 404。
  // 去掉前导 `/`，让它相对当前页面（站点根）解析，根路径与子路径部署都能用。
  const resolvePath = (value) => String(value || "").replace(/^\/+/, "");

  if (!body) return;

  if (!post) {
    titleEl.textContent = "没有找到这篇笔记";
    body.innerHTML = `
      <p class="post-loading">请求的 <code>${escapeHtml(requestedId)}</code> 不在索引里。可以从
      <a href="index.html#notes">笔记库</a> 重新选择，或检查 <code>data/posts.js</code> 是否已用
      <code>python tools/build_index.py</code> 重新生成。</p>`;
    return;
  }

  /* ---------------------------------------------------------------- 元信息 */

  document.title = `${post.title} · 寒梦 — Build in Public`;
  titleEl.textContent = post.title;
  document.querySelector("[data-meta-category]").textContent = post.categoryLabel;
  document.querySelector("[data-meta-updated]").textContent = `更新 ${formatDate(post.updated)}`;
  document.querySelector("[data-meta-words]").textContent = `${post.words.toLocaleString("en-US")} 字`;
  document.querySelector("[data-meta-minutes]").textContent = `约 ${post.minutes} 分钟`;
  document.querySelector("[data-breadcrumb]").innerHTML = `笔记 / <b>${escapeHtml(post.categoryLabel)}</b> / ${escapeHtml(post.title)}`;
  document.querySelector("[data-meta-tags]").innerHTML = post.tags
    .map((tag) => `<a href="index.html?tag=${encodeURIComponent(tag)}">#${escapeHtml(tag)}</a>`)
    .join("");
  const source = document.querySelector("[data-meta-source]");
  source.href = resolvePath(post.file);
  source.textContent = `content/posts/${post.id}.md`;

  /* ------------------------------------------------------- Markdown 预处理 */

  const BLOCK_MATH = /\$\$([\s\S]{1,600}?)\$\$/g;
  const INLINE_MATH = /\\\(([\s\S]{1,300}?)\\\)/g;
  const ALERTS = { "[!TIP]": "tip", "[!NOTE]": "note", "[!WARNING]": "warning", "[!DANGER]": "danger" };
  const LANG_LABEL = {
    py: "Python", python: "Python", js: "JavaScript", javascript: "JavaScript", jsx: "JSX",
    ts: "TypeScript", typescript: "TypeScript", sh: "Shell", bash: "Bash", shell: "Shell",
    ps: "PowerShell", powershell: "PowerShell", cmd: "CMD", adb: "ADB", json: "JSON",
    yaml: "YAML", ini: "INI", html: "HTML", vue: "Vue", md: "Markdown", markdown: "Markdown",
    text: "Text", txt: "Text", mermaid: "Mermaid", sql: "SQL",
  };

  const stash = [];
  const placeholder = (token) => {
    stash.push(token);
    return `@@MATH${stash.length - 1}@@`;
  };

  const prepare = (raw) => {
    let text = raw.replace(/^---\r?\n[\s\S]*?\r?\n---\r?\n?/, "");
    text = text.replace(BLOCK_MATH, (match) => placeholder(`<div class="math-block">${escapeHtml(match.slice(2, -2).trim())}</div>`));
    text = text.replace(INLINE_MATH, (match) => placeholder(`<span class="math-inline">${escapeHtml(match.slice(2, -2).trim())}</span>`));
    return text;
  };

  const restore = (html) =>
    html.replace(/@@MATH(\d+)@@/g, (match, order) => stash[Number(order)] ?? match);

  /* ------------------------------------------------------------- 渲染 */

  const slugify = (value) => {
    const base = value
      .trim()
      .toLowerCase()
      .replace(/[\s]+/g, "-")
      .replace(/[^\w\u4e00-\u9fff-]/g, "")
      .replace(/-+/g, "-")
      .replace(/^-|-$/g, "");
    return base || "section";
  };

  const usedSlugs = new Map();
  const uniqueSlug = (value) => {
    const stem = slugify(value) || "section";
    const seen = usedSlugs.get(stem) || 0;
    usedSlugs.set(stem, seen + 1);
    return seen ? `${stem}-${seen + 1}` : stem;
  };

  const enhance = (root) => {
    /* 标题：加锚点 id，供目录跳转 */
    const headings = [];
    root.querySelectorAll("h1, h2, h3, h4, h5").forEach((heading) => {
      const level = Number(heading.tagName.slice(1));
      if (level > 4) return;
      const id = uniqueSlug(heading.textContent || "标题");
      heading.id = id;
      headings.push({ id, level, text: (heading.textContent || "").trim() });

      const anchor = document.createElement("a");
      anchor.className = "heading-anchor";
      anchor.href = `#${id}`;
      anchor.setAttribute("aria-hidden", "true");
      anchor.textContent = "#";
      heading.appendChild(anchor);
    });

    /* 代码块：语言标签 + 复制按钮 + 高亮 */
    root.querySelectorAll("pre").forEach((pre) => {
      const code = pre.querySelector("code");
      if (!code) return;

      const language = (Array.from(code.classList).find((cls) => cls.startsWith("language-")) || "").replace("language-", "");
      if (window.hljs) {
        try {
          if (language && hljs.getLanguage(language)) hljs.highlightElement(code);
          else hljs.highlightAuto(code).value && (code.innerHTML = hljs.highlightAuto(code.textContent).value);
        } catch (_) {
          /* 高亮失败不影响阅读 */
        }
      }
      code.classList.add("hljs");

      if (language === "mermaid") {
        const note = document.createElement("p");
        note.className = "code-note";
        note.textContent = "mermaid 流程图源码（本站不加载渲染器，保留原始定义）";
        pre.after(note);
      }

      const head = document.createElement("div");
      head.className = "code-head";
      head.innerHTML = `<span>${escapeHtml(LANG_LABEL[language] || language || "code")}</span>`;

      const button = document.createElement("button");
      button.type = "button";
      button.textContent = "复制";
      button.addEventListener("click", async () => {
        const text = code.textContent;
        try {
          await navigator.clipboard.writeText(text);
        } catch (_) {
          const helper = document.createElement("textarea");
          helper.value = text;
          helper.style.position = "fixed";
          helper.style.opacity = "0";
          document.body.appendChild(helper);
          helper.select();
          document.execCommand("copy");
          helper.remove();
        }
        button.textContent = "已复制";
        window.setTimeout(() => (button.textContent = "复制"), 1600);
      });
      head.appendChild(button);
      pre.prepend(head);
    });

    /* 表格：窄屏可横向滚动 */
    root.querySelectorAll("table").forEach((table) => {
      const wrap = document.createElement("div");
      wrap.className = "table-wrap";
      table.replaceWith(wrap);
      wrap.appendChild(table);
    });

    /* 图片：懒加载 + 点击放大；旧站有十几张图从未提交，缺图时给一行说明 */
    root.querySelectorAll("img").forEach((img) => {
      // Markdown 里的图片是绝对路径 `/assets/...`。站点部署在 GitHub Pages
      // 项目页（子路径 /personal/）时，前导 `/` 会指向域名根导致 404。
      // 这里把站内绝对路径改回相对当前页面（站点根）解析。
      const src = img.getAttribute("src") || "";
      if (/^\/assets\//i.test(src) || /^\/content\//i.test(src)) {
        img.src = src.replace(/^\/+/, "");
      }
      img.loading = "lazy";
      img.decoding = "async";
      img.addEventListener("click", () => openLightbox(img));
      img.addEventListener("error", () => {
        const hint = document.createElement("span");
        hint.className = "img-missing";
        hint.textContent = `图片缺失：${img.getAttribute("src")}`;
        img.replaceWith(hint);
      });
    });

    /* 迁移过来的 ::: tip / ::: warning 容器 */
    root.querySelectorAll("blockquote").forEach((quote) => {
      const first = quote.querySelector("p");
      const label = (first?.textContent || "").trim().match(/^\[(TIP|NOTE|WARNING|DANGER)\]/i);
      if (!label) return;
      const kind = ALERTS[label[0].toUpperCase()] || "note";
      quote.classList.add("md-alert", `md-alert--${kind}`);
      const tag = document.createElement("span");
      tag.className = "md-alert-label";
      tag.textContent = { tip: "提示", note: "说明", warning: "注意", danger: "警告" }[kind];
      first.textContent = first.textContent.replace(label[0], "").trim();
      quote.prepend(tag);
    });

    /* 正文里指向另一篇 .md 的相对链接，换成文章页地址 */
    root.querySelectorAll("a[href]").forEach((link) => {
      const href = link.getAttribute("href") || "";
      if (href.startsWith("#") || /^[a-z][a-z0-9+.-]*:/i.test(href) || href.startsWith("//")) return;
      if (!/\.md$/i.test(href)) return;
      let path = decodeURIComponent(href.split("#")[0].split("?")[0]);
      path = path.replace(/^\.?\/?(content\/)?(posts\/)?/, "");
      const id = path.replace(/\.md$/i, "");
      if (POSTS.some((item) => item.id === id)) {
        link.setAttribute("href", `post.html?id=${encodeURIComponent(id)}`);
      }
    });

    /* 站内链接指向 index/post 时保持可点 */
    root.querySelectorAll('a[href^="#"]').forEach((link) => {
      link.addEventListener("click", (event) => {
        const target = document.getElementById(link.getAttribute("href").slice(1));
        if (!target) return;
        event.preventDefault();
        target.scrollIntoView({ behavior: "smooth", block: "start" });
        history.replaceState(null, "", link.getAttribute("href"));
      });
    });

    return headings;
  };

  const openLightbox = (img) => {
    const layer = document.createElement("div");
    layer.className = "lightbox";
    layer.innerHTML = `<button class="lightbox-close" type="button" aria-label="关闭">✕</button><img alt="">`;
    layer.querySelector("img").src = img.currentSrc || img.src;
    layer.querySelector("img").alt = img.alt || "";
    document.body.appendChild(layer);
    requestAnimationFrame(() => layer.classList.add("is-open"));
    const close = () => {
      layer.classList.remove("is-open");
      window.setTimeout(() => layer.remove(), 200);
      document.removeEventListener("keydown", onKey);
    };
    const onKey = (event) => event.key === "Escape" && close();
    layer.addEventListener("click", close);
    document.addEventListener("keydown", onKey);
  };

  /* ---------------------------------------------------------------- 目录 */

  let headings = [];

  const buildToc = () => {
    if (!tocList || !headings.length) return;
    const meaningful = headings.filter((item) => item.text && item.text.length <= 60);
    if (meaningful.length < 3) return;

    tocList.innerHTML = meaningful
      .map((item) => `<li><a class="toc-${item.level}" href="#${item.id}">${escapeHtml(item.text)}</a></li>`)
      .join("");
    if (tocPanel) tocPanel.hidden = false;

    const links = Array.from(tocList.querySelectorAll("a"));
    let frame = 0;

    const spy = () => {
      frame = 0;
      const line = 150;
      let activeIndex = 0;
      headings.forEach((item, position) => {
        const element = document.getElementById(item.id);
        if (element && element.getBoundingClientRect().top <= line) activeIndex = position;
      });
      links.forEach((link, position) => link.classList.toggle("is-active", position === activeIndex));
      if (tocMarker) {
        const ratio = headings.length > 1 ? activeIndex / (headings.length - 1) : 0;
        const track = tocPanel?.clientHeight || 0;
        tocMarker.style.transform = `translateY(${(track - 34) * ratio}px)`;
      }
    };

    const schedule = () => {
      if (!frame) frame = requestAnimationFrame(spy);
    };
    window.addEventListener("scroll", schedule, { passive: true });
    window.addEventListener("resize", schedule, { passive: true });
    spy();
  };

  /* ------------------------------------------------------------ 相邻 / 相关 */

  const renderNav = () => {
    const nav = document.querySelector("[data-post-nav]");
    if (!nav) return;
    const previous = POSTS[index - 1];
    const next = POSTS[index + 1];
    const cell = (item, dir) =>
      item
        ? `<a href="post.html?id=${encodeURIComponent(item.id)}" data-dir="${dir}">
             <small>${dir === "prev" ? "上一篇" : "下一篇"}</small>
             <strong>${escapeHtml(item.title)}</strong>
             <small>${escapeHtml(item.categoryLabel)} · ${formatDate(item.updated)}</small>
           </a>`
        : `<span></span>`;
    nav.innerHTML = cell(previous, "prev") + cell(next, "next");
  };

  const renderRelated = () => {
    const ranked = POSTS.filter((item) => item.id !== post.id)
      .map((item) => {
        const shared = item.tags.filter((tag) => post.tags.includes(tag)).length;
        return { item, score: shared * 3 + (item.category === post.category ? 2 : 0) };
      })
      .filter((entry) => entry.score > 0)
      .sort((a, b) => b.score - a.score || b.item.words - a.item.words)
      .slice(0, 6);

    if (!ranked.length) return;

    const section = document.createElement("section");
    section.className = "post-related";
    section.innerHTML = `
      <h2 class="related-title">相关笔记</h2>
      <div class="related-grid">
        ${ranked
          .map(
            ({ item }) => `
          <a class="related-card" href="post.html?id=${encodeURIComponent(item.id)}">
            <span>${escapeHtml(item.categoryLabel)}</span>
            <strong>${escapeHtml(item.title)}</strong>
            <small>${item.minutes} min · ${formatDate(item.updated)}</small>
          </a>`
          )
          .join("")}
      </div>`;
    // .post-body 是 .post-layout（grid-template-columns: 240px minmax(0,1fr)）的子项。
    // 直接 body.after() 会让 section 成为网格第 3 项，被自动放到下一行第一列
    // （240px 的目录列）里，导致「相关笔记」被压成 240px 宽。
    // 改为插到整个 .post-layout 之后，让它占满 .post-shell 的容器宽度。
    const layout = body.closest(".post-layout") || body.parentElement;
    layout.after(section);
  };

  /* ---------------------------------------------------------- 主题与高亮 */

  const syncHighlightTheme = () => {
    const dark = document.documentElement.dataset.theme !== "light";
    const darkLink = document.getElementById("hl-dark");
    const lightLink = document.getElementById("hl-light");
    if (darkLink) darkLink.media = dark ? "all" : "not all";
    if (lightLink) lightLink.media = dark ? "not all" : "all";
  };

  new MutationObserver(syncHighlightTheme).observe(document.documentElement, {
    attributes: true,
    attributeFilter: ["data-theme"],
  });
  syncHighlightTheme();

  /* ---------------------------------------------------------- 返回顶部 */

  const fab = document.querySelector("[data-fab-top]");
  const goTop = (event) => {
    event.preventDefault();
    window.scrollTo({ top: 0, behavior: "smooth" });
  };
  document.querySelector("[data-back-to-top]")?.addEventListener("click", goTop);

  if (fab) {
    let fabFrame = 0;
    const syncFab = () => {
      fabFrame = 0;
      const past = (window.scrollY || document.documentElement.scrollTop) > window.innerHeight * 0.8;
      fab.hidden = !past;
      fab.classList.toggle("is-visible", past);
    };
    const scheduleFab = () => {
      if (!fabFrame) fabFrame = requestAnimationFrame(syncFab);
    };
    window.addEventListener("scroll", scheduleFab, { passive: true });
    fab.addEventListener("click", goTop);
    syncFab();
  }

  /* --------------------------------------------------------------- 加载 */

  body.innerHTML = '<p class="post-loading">正在载入 Markdown…</p>';

  fetch(resolvePath(post.file), { cache: "no-store" })
    .then((response) => {
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      return response.text();
    })
    .then((raw) => {
      const source = prepare(raw);
      const html = window.marked
        ? marked.parse(source, { gfm: true, breaks: true, headerIds: false, mangle: false })
        : `<pre>${escapeHtml(source)}</pre>`;
      const safe = window.DOMPurify ? DOMPurify.sanitize(restore(html)) : restore(html);

      body.innerHTML = safe;
      body.classList.add("prose");
      headings = enhance(body);
      buildToc();
      renderNav();
      renderRelated();

      // 带 #hash 进入时，等 DOM 就绪后再定位
      if (window.location.hash) {
        const target = document.getElementById(window.location.hash.slice(1));
        if (target) requestAnimationFrame(() => target.scrollIntoView({ block: "start" }));
      }
    })
    .catch((error) => {
      body.innerHTML = `
        <p class="post-loading">读取 <code>${escapeHtml(post.file)}</code> 失败：${escapeHtml(error.message)}。</p>
        <p class="post-loading">本站通过 fetch 读取 Markdown，必须用静态服务器打开：<code>python -m http.server 8000</code>，
        然后访问 <code>http://localhost:8000/post.html?id=${encodeURIComponent(post.id)}</code>。</p>`;
      renderNav();
    });
})();