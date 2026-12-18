/* ==========================================================================
   blog.js — 首页渲染层
   读取 data/projects.js 与 data/posts.js，生成在研项目、主题地图、笔记库、
   长文与动态。本文件必须在 assets/site.js 之前加载：site.js 在初始化时才会
   绑定 reveal / 卡片倾斜 / 筛选，先渲染好 DOM 才能一并接管。
   ========================================================================== */

(() => {
  "use strict";

  const PROJECTS = Array.isArray(window.GH_PROJECTS) ? window.GH_PROJECTS : [];
  const POSTS = Array.isArray(window.BLOG_POSTS) ? window.BLOG_POSTS : [];

  const CATEGORIES = [
    { key: "modelstudy", label: "大模型应用开发", index: "M / 01", blurb: "Transformer 原理、RAG 全链路、LangChain、Function Calling、微调与量化、vLLM 推理部署。" },
    { key: "agent", label: "Agent 工程", index: "A / 02", blurb: "上下文工程、Agent 工程结构、技能与工具的边界，以及企业级 RAG 的落地拆解。" },
    { key: "mcpstudy", label: "MCP", index: "C / 03", blurb: "MCP 协议本身、IDE 接入 MCP Server 的实操，以及值得用的 MCP 工具清单。" },
    { key: "pystudy", label: "Python", index: "P / 04", blurb: "语法细节、切片与推导式、类与魔术方法、异常与并发，numpy / pandas 的常用姿势。" },
    { key: "algorithm", label: "算法", index: "D / 05", blurb: "排序、双指针、二分、动态规划、贪心、二叉树与链表的手写题与思路整理。" },
    { key: "other", label: "工程工具链", index: "T / 06", blurb: "conda、uv、git、PyTorch、Transformers、SwanLab、LoRA 手撕——日常真正在用的那套。" },
    { key: "react", label: "React", index: "R / 07", blurb: "React 基础与进阶、Context、状态管理方案对比与服务端渲染。" },
    { key: "reactnative", label: "React Native", index: "N / 08", blurb: "RN 环境搭建、新架构（JSI / Fabric / Turbo Modules）与踩坑记录。" },
    { key: "vue", label: "Vue", index: "V / 09", blurb: "Vue2 与 Vue3 的差异、响应式原理、路由与状态管理、attrs 与 listeners。" },
  ];

  const CATEGORY_ORDER = CATEGORIES.reduce((map, item, i) => {
    map[item.key] = i;
    return map;
  }, {});

  const CATEGORY_LABEL = CATEGORIES.reduce((map, item) => {
    map[item.key] = item.label;
    return map;
  }, {});

  const CATEGORY_SHORT = {
    modelstudy: "LLM",
    agent: "Agent",
    mcpstudy: "MCP",
    pystudy: "Python",
    algorithm: "Algo",
    other: "Tools",
    react: "React",
    reactnative: "RN",
    vue: "Vue",
  };

  const STATUS_CLASS = {
    开发中: "venue--accent",
    已上线: "venue--selected",
    维护中: "",
    实验: "venue--award",
    研究中: "venue--award",
  };

  const PAGE_SIZE = 12;

  const $ = (selector, scope = document) => scope.querySelector(selector);
  const $$ = (selector, scope = document) => Array.from(scope.querySelectorAll(selector));

  const escapeHtml = (value) =>
    String(value == null ? "" : value).replace(/[&<>"']/g, (ch) => ({
      "&": "&amp;",
      "<": "&lt;",
      ">": "&gt;",
      '"': "&quot;",
      "'": "&#39;",
    })[ch]);

  const formatDate = (value) => {
    if (!value) return "";
    const [year, month, day] = String(value).split("-");
    if (!year || !month || !day) return String(value);
    return `${year}.${month}.${day}`;
  };

  const monthLabel = (value) => {
    const [year, month] = String(value || "").split("-");
    if (!year || !month) return String(value || "");
    return `${year} 年 ${Number(month)} 月`;
  };

  const relativeDays = (value) => {
    const stamp = Date.parse(`${value}T00:00:00`);
    if (Number.isNaN(stamp)) return "";
    const days = Math.round((Date.now() - stamp) / 86400000);
    if (days <= 0) return "今天";
    if (days === 1) return "昨天";
    if (days < 30) return `${days} 天前`;
    if (days < 365) return `${Math.round(days / 30)} 个月前`;
    return `${(days / 365).toFixed(1)} 年前`;
  };

  /* Deterministic sparkline so a repository always draws the same bars. */
  const sparkline = (seed, bars = 18) => {
    let hash = 0;
    for (let i = 0; i < seed.length; i += 1) hash = (hash * 31 + seed.charCodeAt(i)) >>> 0;
    const heights = [];
    for (let i = 0; i < bars; i += 1) {
      hash = (hash * 1103515245 + 12345) >>> 0;
      heights.push(22 + ((hash >>> 8) % 78));
    }
    return heights;
  };

  /* ---------------------------------------------------------------------- */
  /* 01 在研仓库                                                             */
  /* ---------------------------------------------------------------------- */

  const renderProjects = () => {
    const grid = $("[data-project-grid]");
    if (!grid || !PROJECTS.length) return;

    $("[data-projects-loading]")?.remove();

    const markup = PROJECTS.map((project) => {
      const feature = project.featured ? " project-card--feature" : "";
      const bars = sparkline(project.name)
        .map((h) => `<i style="height:${h}%"></i>`)
        .join("");
      const topics = (project.topics || []).join(" ");
      const language = project.language ? `<b>${escapeHtml(project.language)}</b>` : "";
      const pushed = project.pushedAt
        ? `<span>最近更新 ${formatDate(project.pushedAt)} · ${relativeDays(project.pushedAt)}</span>`
        : "";

      return `
        <article class="project-card project-card--repo${feature} reveal" data-topics="${escapeHtml(topics)}" id="repo-${escapeHtml(project.name)}">
          <div class="repo-visual">
            <p class="repo-name">
              <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 19c-4 1.3-4-2.2-5.6-2.7M15 21v-3.4c0-1 .1-1.4-.5-2 .7-.1 1.5-.4 2.1-.9.6-.5.9-1.3.9-2.4-.2-1.1-.8-2-1.7-2.6.2-.6.2-1.4-.1-2.1 0 0-.7-.2-2.2.8a7.6 7.6 0 0 0-4 0C7.9 5.4 7.2 5.6 7.2 5.6c-.3.7-.3 1.5-.1 2.1-.9.6-1.5 1.5-1.7 2.6 0 1.1.3 1.9.9 2.4.6.5 1.4.8 2.1.9-.6.6-.6 1.2-.5 2V21"/></svg>
              ${escapeHtml(project.name)}
            </p>
            <div class="repo-graph" aria-hidden="true">${bars}</div>
            <p class="repo-meta-row">${language}${pushed}</p>
          </div>
          <div class="project-body">
            <div class="project-meta">
              <span class="venue ${STATUS_CLASS[project.status] || ""} repo-status">${escapeHtml(project.status)}</span>
              <span>${escapeHtml(project.highlights || "")}</span>
              <span class="repo-stars">★ ${project.stars}</span>
            </div>
            <h3>${escapeHtml(project.apiDescription || project.description)}</h3>
            <p class="project-summary">${escapeHtml(project.description)}</p>
            <div class="project-evidence">
              <span>fork ${project.forks}</span>
              ${project.isFork ? "<span>fork 仓库 · 研究中</span>" : "<span>原创仓库</span>"}
              ${(project.topics || []).map((t) => `<span>#${escapeHtml(t)}</span>`).join("")}
            </div>
            <div class="resource-row">
              <a href="${escapeHtml(project.url)}" target="_blank" rel="noreferrer">GitHub</a>
              <a href="${escapeHtml(project.url)}/commits" target="_blank" rel="noreferrer">提交记录</a>
              <a href="${escapeHtml(project.url)}/issues" target="_blank" rel="noreferrer">Issues</a>
            </div>
          </div>
        </article>`;
    }).join("");

    grid.insertAdjacentHTML("beforeend", markup);

    const total = $("[data-project-total]");
    if (total) total.textContent = String(PROJECTS.length);
    const resultCount = $("[data-result-count]");
    if (resultCount) resultCount.textContent = String(PROJECTS.length);
  };

  /* ---------------------------------------------------------------------- */
  /* 02 主题地图                                                             */
  /* ---------------------------------------------------------------------- */

  const renderCategories = () => {
    const grid = $("[data-category-grid]");
    if (!grid) return;

    grid.innerHTML = CATEGORIES.map((category) => {
      const count = POSTS.filter((post) => post.category === category.key).length;
      const latest = POSTS.filter((post) => post.category === category.key)[0];
      return `
        <a class="theme-card reveal" href="#library" data-category-jump="${category.key}">
          <span class="theme-index">${category.index}</span>
          <h3>${category.label}</h3>
          <p>${category.blurb}</p>
          <span class="theme-card-count"><b>${count}</b> 篇${latest ? ` · 最近 ${formatDate(latest.updated)}` : ""}</span>
          <span class="theme-arrow" aria-hidden="true">↘</span>
        </a>`;
    }).join("");
  };

  /* ---------------------------------------------------------------------- */
  /* 03 笔记库                                                               */
  /* ---------------------------------------------------------------------- */

  const state = { query: "", tag: "all", category: "all", sort: "recent", shown: PAGE_SIZE };

  // 支持 index.html?tag=RAG / ?category=modelstudy / ?q=xxx 直接定位到笔记库
  const entry = new URLSearchParams(window.location.search);
  if (entry.get("tag")) state.tag = entry.get("tag");
  if (entry.get("category")) state.category = entry.get("category");
  if (entry.get("q")) state.query = entry.get("q");

  const matchesQuery = (post, query) => {
    if (!query) return true;
    const haystack = `${post.title} ${post.excerpt} ${post.tags.join(" ")} ${post.categoryLabel} ${post.id}`.toLowerCase();
    return query.split(/\s+/).filter(Boolean).every((token) => haystack.includes(token));
  };

  const filteredPosts = () => {
    const query = state.query.trim().toLowerCase();
    const list = POSTS.filter(
      (post) =>
        matchesQuery(post, query) &&
        (state.tag === "all" || post.tags.includes(state.tag)) &&
        (state.category === "all" || post.category === state.category)
    );

    if (state.sort === "depth") {
      list.sort((a, b) => b.words - a.words || a.title.localeCompare(b.title, "zh-CN"));
    } else if (state.sort === "category") {
      list.sort(
        (a, b) =>
          (CATEGORY_ORDER[a.category] ?? 99) - (CATEGORY_ORDER[b.category] ?? 99) ||
          b.updated.localeCompare(a.updated)
      );
    } else {
      list.sort((a, b) => b.updated.localeCompare(a.updated) || b.words - a.words);
    }
    return list;
  };

  const highlight = (text, query) => {
    const safe = escapeHtml(text);
    const tokens = query.trim().split(/\s+/).filter((token) => token.length > 1);
    if (!tokens.length) return safe;
    const pattern = new RegExp(`(${tokens.map((t) => t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).join("|")})`, "gi");
    return safe.replace(pattern, "<mark>$1</mark>");
  };

  const noteCard = (post, index, query) => {
    const wide = index === 0 && (post.pinned || state.query || state.category !== "all");
    const pinned = post.pinned ? " note-card--pinned" : "";
    const href = `post.html?id=${encodeURIComponent(post.id)}`;
    return `
      <article class="note-card${wide ? " note-card--wide" : ""}${pinned} reveal is-visible">
        ${post.pinned ? '<span class="note-card-mark">★ 长文</span>' : ""}
        <div class="note-card-top">
          <span class="venue venue--accent">${CATEGORY_SHORT[post.category] || escapeHtml(post.category)}</span>
          <span>${escapeHtml(post.categoryLabel)}</span>
          <span class="note-date">${formatDate(post.updated)}</span>
        </div>
        <h3>${highlight(post.title, query)}</h3>
        <p>${wide && post.pinNote ? escapeHtml(post.pinNote) : highlight(post.excerpt, query)}</p>
        <div class="note-tags">
          <span>${post.words.toLocaleString("en-US")} 字</span>
          <span>${post.minutes} min</span>
          ${post.tags.slice(0, wide ? 5 : 3).map((tag) => `<span>#${escapeHtml(tag)}</span>`).join("")}
        </div>
        <a class="note-card-link" href="${href}" aria-label="阅读《${escapeHtml(post.title)}》"></a>
      </article>`;
  };

  const renderNotes = () => {
    const grid = $("[data-note-grid]");
    if (!grid) return;

    const list = filteredPosts();
    const visible = list.slice(0, state.shown);
    grid.innerHTML = visible.map((post, index) => noteCard(post, index, state.query)).join("");

    const count = $("[data-note-count]");
    if (count) count.textContent = String(list.length);

    const empty = $("[data-note-empty]");
    if (empty) empty.hidden = list.length !== 0;

    const more = $("[data-load-more]");
    if (more) {
      more.hidden = list.length <= state.shown;
      more.textContent = `展开更多（还有 ${Math.max(0, list.length - state.shown)} 篇）`;
    }

    const filter = $("[data-category-filter]");
    if (filter) {
      const label = CATEGORY_LABEL[state.category];
      const active = state.category !== "all" && Boolean(label);
      filter.hidden = !active;
      if (active) filter.textContent = `主题：${label} ×`;
    }
  };

  const bindLibrary = () => {
    const input = $("#note-search");
    if (input && state.query) input.value = state.query;
    if (input) {
      let frame = 0;
      input.addEventListener("input", () => {
        window.clearTimeout(frame);
        frame = window.setTimeout(() => {
          state.query = input.value;
          state.shown = PAGE_SIZE;
          renderNotes();
        }, 120);
      });
    }

    document.addEventListener("keydown", (event) => {
      if (event.key === "/" && document.activeElement !== input) {
        const target = event.target;
        if (target && ["INPUT", "TEXTAREA"].includes(target.tagName)) return;
        event.preventDefault();
        input?.focus();
        input?.scrollIntoView({ behavior: "smooth", block: "center" });
      }
      if (event.key === "Escape" && document.activeElement === input) {
        input.value = "";
        state.query = "";
        state.shown = PAGE_SIZE;
        renderNotes();
      }
    });

    $$("[data-tag]").forEach((chip) => {
      chip.addEventListener("click", () => {
        state.tag = chip.dataset.tag;
        state.shown = PAGE_SIZE;
        $$("[data-tag]").forEach((other) => {
          const active = other.dataset.tag === state.tag;
          other.classList.toggle("is-active", active);
          other.setAttribute("aria-pressed", String(active));
        });
        renderNotes();
      });
    });

    $$("[data-sort]").forEach((button) => {
      button.addEventListener("click", () => {
        state.sort = button.dataset.sort;
        state.shown = PAGE_SIZE;
        $$("[data-sort]").forEach((other) => other.classList.toggle("is-active", other === button));
        renderNotes();
      });
    });

    // 入站参数落到 UI 状态上：同步 chip 高亮，并直接滚到笔记库
    if (state.tag !== "all" || state.category !== "all" || state.query) {
      $$("[data-tag]").forEach((chip) => {
        const active = chip.dataset.tag === state.tag;
        chip.classList.toggle("is-active", active);
        chip.setAttribute("aria-pressed", String(active));
      });
      if (state.tag !== "all" && !$$("[data-tag]").some((chip) => chip.dataset.tag === state.tag)) {
        const extra = document.createElement("button");
        extra.type = "button";
        extra.className = "chip is-active";
        extra.dataset.tag = state.tag;
        extra.setAttribute("aria-pressed", "true");
        extra.textContent = `#${state.tag}`;
        extra.addEventListener("click", () => {
          state.tag = "all";
          window.location.href = "index.html#notes";
        });
        $(".library-chips")?.appendChild(extra);
      }
      renderNotes();
      window.setTimeout(() => $("#library")?.scrollIntoView({ behavior: "smooth", block: "start" }), 240);
    }

    $("[data-load-more]")?.addEventListener("click", () => {
      state.shown += PAGE_SIZE;
      renderNotes();
    });

    $$("[data-category-jump]").forEach((card) => {
      card.addEventListener("click", (event) => {
        if (card.tagName !== "A" || card.getAttribute("href") === "#library") event.preventDefault();
        // 主题卡表达「看这个方向」，与标签叠加容易筛成空结果，这里以主题为准
        state.category = card.dataset.categoryJump;
        state.tag = "all";
        $$("[data-tag]").forEach((chip) => {
          const active = chip.dataset.tag === "all";
          chip.classList.toggle("is-active", active);
          chip.setAttribute("aria-pressed", String(active));
        });
        state.shown = PAGE_SIZE;
        renderNotes();
        $("#library")?.scrollIntoView({ behavior: "smooth", block: "start" });
      });
    });

    $("[data-category-filter]")?.addEventListener("click", () => {
      state.category = "all";
      state.shown = PAGE_SIZE;
      renderNotes();
    });
  };

  /* ---------------------------------------------------------------------- */
  /* 04 长文 / 05 动态 / hero 摘要                                           */
  /* ---------------------------------------------------------------------- */

  const renderPinned = () => {
    const list = $("[data-pinned-list]");
    if (!list) return;

    const pinned = POSTS.filter((post) => post.pinned);
    const source = pinned.length ? pinned : POSTS.slice().sort((a, b) => b.words - a.words).slice(0, 6);

    list.innerHTML = source
      .map((post, index) => `
        <a class="writing-item reveal" href="post.html?id=${encodeURIComponent(post.id)}">
          <span class="writing-rank" aria-hidden="true">${String(index + 1).padStart(2, "0")}</span>
          <span class="writing-main">
            <h3>${escapeHtml(post.title)}</h3>
            <p>${escapeHtml(post.pinNote || post.excerpt)}</p>
          </span>
          <span class="writing-side">
            <span>${CATEGORY_SHORT[post.category] || ""} · ${post.minutes} min</span>
            <b>${post.words.toLocaleString("en-US")} 字</b>
            <span class="writing-arrow" aria-hidden="true">→</span>
          </span>
        </a>`)
      .join("");
  };

  const renderSignals = () => {
    const list = $("[data-signal-list]");
    if (!list) return;

    const notes = POSTS.slice()
      .sort((a, b) => b.updated.localeCompare(a.updated))
      .slice(0, 7)
      .map((post) => ({
        date: post.updated,
        kind: "笔记更新",
        title: post.title,
        text: `${post.categoryLabel} · ${post.words.toLocaleString("en-US")} 字${post.tags.length ? ` · ${post.tags.slice(0, 3).map((t) => `#${t}`).join(" ")}` : ""}`,
        href: `post.html?id=${encodeURIComponent(post.id)}`,
        mark: "",
      }));

    const repos = PROJECTS.filter((project) => project.pushedAt)
      .sort((a, b) => b.pushedAt.localeCompare(a.pushedAt))
      .slice(0, 4)
      .map((project) => ({
        date: project.pushedAt,
        kind: `仓库 · ${project.status}`,
        title: `${project.name} 有新提交`,
        text: project.description,
        href: project.url,
        mark: `★${project.stars}`,
      }));

    const total = POSTS.reduce((sum, post) => sum + post.words, 0);
    const oldest = POSTS.slice().sort((a, b) => a.updated.localeCompare(b.updated))[0];
    const summary = {
      date: oldest ? oldest.updated : "",
      kind: "累计",
      title: `${POSTS.length} 篇笔记，${(total / 10000).toFixed(1)} 万字`,
      text: `最早的一篇写于 ${oldest ? monthLabel(oldest.updated) : "2021 年"}；全部由 Markdown 直接渲染，无构建步骤。`,
      href: "#notes",
      mark: String(POSTS.length),
    };

    const items = [...notes, ...repos, summary]
      .filter((item) => item.date)
      .sort((a, b) => b.date.localeCompare(a.date))
      .slice(0, 12);

    list.innerHTML = items
      .map(
        (item) => `
        <a class="news-item reveal" href="${escapeHtml(item.href)}"${item.href.startsWith("http") ? ' target="_blank" rel="noreferrer"' : ""}>
          <time datetime="${escapeHtml(item.date)}">${monthLabel(item.date)}</time>
          <div><span class="news-kind">${escapeHtml(item.kind)}</span><h3>${escapeHtml(item.title)}</h3><p>${escapeHtml(item.text)}</p></div>
          ${item.mark ? `<span class="news-mark" aria-hidden="true">${escapeHtml(item.mark)}</span>` : '<span class="news-arrow" aria-hidden="true">↗</span>'}
        </a>`
      )
      .join("");
  };

  const renderHeroExtras = () => {
    const list = $("[data-hero-updates]");
    if (list && POSTS.length) {
      const recent = POSTS.slice()
        .sort((a, b) => b.updated.localeCompare(a.updated))
        .slice(0, 3);
      list.innerHTML = recent
        .map(
          (post) =>
            `<li><time datetime="${escapeHtml(post.updated)}">${formatDate(post.updated)}</time><a href="post.html?id=${encodeURIComponent(post.id)}">${escapeHtml(post.title)}</a> <span style="color:var(--muted)">· ${escapeHtml(post.categoryLabel)}</span></li>`
        )
        .join("");
    }

    const total = $("[data-notes-total]");
    if (total && POSTS.length) total.textContent = String(POSTS.length);

    const latest = $("[data-latest-note]");
    if (latest && POSTS.length) {
      const newest = POSTS.slice().sort((a, b) => b.updated.localeCompare(a.updated))[0];
      latest.textContent = formatDate(newest.updated);
    }

    // 指标条按真实数据回填，site.js 的滚动计数读的是 data-count
    const metricValues = {
      posts: POSTS.length,
      categories: CATEGORIES.length,
      repos: PROJECTS.length,
    };
    Object.entries(metricValues).forEach(([key, value]) => {
      const metric = $(`[data-metric="${key}"]`);
      if (!metric) return;
      metric.dataset.count = String(value);
      metric.textContent = String(value);
    });
  };

  /* ---------------------------------------------------------------------- */

  renderProjects();
  renderCategories();
  renderNotes();
  renderPinned();
  renderSignals();
  renderHeroExtras();
  bindLibrary();
})();