/**
 * PYQ Studio — Pure Static Exam Preparation & PYQ Analysis App.
 * Hash-routed (#/ and #subject/<slug>) with relative fetches for GitHub Pages.
 */
(function (global) {
  const DATA_INDEX_URL = "./data/index.json";

  const state = {
    index: null,
    subjectCache: {},
    currentRoute: { view: "home", slug: null, query: {} },
    studyMode: "ranked", // "ranked" | "syllabus" | "mock"
    allExpanded: false,
    mockPaper: null,
    filters: {
      search: "",
      sortBy: "importance", // "importance" | "repeats" | "unit" | "marks"
      tier: "all",          // "all" | "High" | "Medium" | "Low"
      unit: "all",          // "all" | unitNumber string
      repeatedOnly: false,
      bookmarkedOnly: false,
      unlearnedOnly: false,
    },
  };

  const els = {};

  function cacheElements() {
    els.main = document.getElementById("mainContent");
    els.sidebar = document.getElementById("sidebar");
    els.sidebarBackdrop = document.getElementById("sidebarBackdrop");
    els.mobileMenuBtn = document.getElementById("mobileMenuBtn");
    els.sidebarCloseBtn = document.getElementById("sidebarCloseBtn");
    els.sidebarSubjects = document.getElementById("sidebarSubjects");
    els.sidebarMasteryPct = document.getElementById("sidebarMasteryPct");
    els.sidebarMasteryBar = document.getElementById("sidebarMasteryBar");
    els.sidebarMasteryMeta = document.getElementById("sidebarMasteryMeta");
    els.toast = document.getElementById("appToast");
    els.exportBtn = document.getElementById("exportProgressBtn");
    els.importInput = document.getElementById("importProgressInput");
  }

  function showToast(msg) {
    if (!els.toast) return;
    els.toast.textContent = msg;
    els.toast.classList.add("visible");
    clearTimeout(showToast._timer);
    showToast._timer = setTimeout(() => {
      els.toast.classList.remove("visible");
    }, 2400);
  }

  async function copyToClipboard(text) {
    if (navigator.clipboard && window.isSecureContext) {
      await navigator.clipboard.writeText(text);
      return;
    }
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.top = "-9999px";
    ta.style.left = "-9999px";
    document.body.appendChild(ta);
    ta.select();
    const ok = document.execCommand("copy");
    document.body.removeChild(ta);
    if (!ok) {
      throw new Error("Copy command failed");
    }
  }

  const AI_PROVIDER_KEY = "pyq_ai_provider";
  const AI_PROVIDERS = {
    chatgpt: {
      label: "ChatGPT",
      buildUrl: (prompt) => `https://chatgpt.com/?q=${encodeURIComponent(prompt)}`,
    },
    claude: {
      label: "Claude",
      buildUrl: (prompt) => `https://claude.ai/new?q=${encodeURIComponent(prompt)}`,
    },
    perplexity: {
      label: "Perplexity",
      buildUrl: (prompt) => `https://www.perplexity.ai/search?q=${encodeURIComponent(prompt)}`,
    },
  };

  function getPreferredAiProvider() {
    try {
      const saved = localStorage.getItem(AI_PROVIDER_KEY);
      if (saved && AI_PROVIDERS[saved]) return saved;
    } catch (_) {}
    return "chatgpt";
  }

  function setPreferredAiProvider(key) {
    if (!AI_PROVIDERS[key]) return;
    try {
      localStorage.setItem(AI_PROVIDER_KEY, key);
    } catch (_) {}
  }

  function buildAiPrompt(q, subj) {
    const subjName = subj.shortName || subj.name || "GTU MCA";
    return `Explain this GTU MCA Sem 3 (${subjName}, Unit ${q.unitNumber}: ${q.unitTitle}, ${q.marks} Marks) exam question clearly with a structured, exam-ready answer, key points, and a concise example or diagram if helpful:\n\n"${q.primaryQuestion}"`;
  }

  function closeAllAiMenus(exceptWrap) {
    document.querySelectorAll(".ai-split-wrap").forEach((wrap) => {
      if (exceptWrap && wrap === exceptWrap) return;
      const menu = wrap.querySelector(".ai-popover-menu");
      const toggle = wrap.querySelector(".ai-menu-toggle");
      if (menu) menu.hidden = true;
      if (toggle) toggle.setAttribute("aria-expanded", "false");
    });
  }

  function syncAiProviderButtons(providerKey) {
    const label = (AI_PROVIDERS[providerKey] || AI_PROVIDERS.chatgpt).label;
    document.querySelectorAll(".ai-split-wrap").forEach((wrap) => {
      const launchBtn = wrap.querySelector(".ai-launch-btn");
      if (launchBtn) {
        launchBtn.title = `Ask ${label} with pre-filled exam prompt`;
        launchBtn.setAttribute("aria-label", `Ask ${label}`);
        const lbl = launchBtn.querySelector(".ai-btn-label");
        if (lbl) lbl.textContent = `Ask ${label}`;
      }
      wrap.querySelectorAll(".ai-menu-item[data-provider]").forEach((item) => {
        item.classList.toggle("is-selected", item.dataset.provider === providerKey);
      });
    });
  }

  function esc(str) {
    return global.SolutionRenderer.escapeHtml(String(str ?? ""));
  }

  function openMobileDrawer() {
    els.sidebar.classList.add("open");
    els.sidebarBackdrop.classList.add("open");
    els.mobileMenuBtn.setAttribute("aria-expanded", "true");
  }

  function closeMobileDrawer() {
    els.sidebar.classList.remove("open");
    els.sidebarBackdrop.classList.remove("open");
    els.mobileMenuBtn.setAttribute("aria-expanded", "false");
  }

  /** Parse hash like `#subject/daa?q=daa-01&mode=syllabus` */
  function parseHash() {
    const raw = (window.location.hash || "#/").replace(/^#\/?/, "");
    const [pathPart, queryStr] = raw.split("?");
    const query = {};
    if (queryStr) {
      for (const pair of queryStr.split("&")) {
        const [k, v] = pair.split("=");
        if (k) query[decodeURIComponent(k)] = decodeURIComponent(v || "");
      }
    }
    const parts = pathPart.split("/").filter(Boolean);
    if (parts[0] === "subject" && parts[1]) {
      return { view: "subject", slug: parts[1], query };
    }
    return { view: "home", slug: null, query };
  }

  async function fetchJSON(url) {
    const res = await fetch(url);
    if (!res.ok) throw new Error(`HTTP ${res.status} loading ${url}`);
    return res.json();
  }

  async function loadIndex() {
    if (!state.index) {
      state.index = await fetchJSON(DATA_INDEX_URL);
    }
    return state.index;
  }

  async function loadSubject(slug) {
    if (!state.subjectCache[slug]) {
      state.subjectCache[slug] = await fetchJSON(`./data/${slug}.json`);
    }
    return state.subjectCache[slug];
  }

  function renderSidebar() {
    if (!state.index) return;
    const allIds = state.index.subjects.flatMap((s) => s.questionIds || []);
    const overall = global.StudyStorage.getStatsForIds(allIds);

    els.sidebarMasteryPct.textContent = `${overall.pct}%`;
    els.sidebarMasteryBar.style.width = `${overall.pct}%`;
    els.sidebarMasteryMeta.textContent = `${overall.learnedCount} / ${overall.total} concepts learned`;

    const homeNav = document.querySelector('.nav-item[data-route="home"]');
    if (homeNav) {
      homeNav.classList.toggle("active", state.currentRoute.view === "home");
    }

    els.sidebarSubjects.innerHTML = state.index.subjects
      .map((subj) => {
        const stats = global.StudyStorage.getStatsForIds(subj.questionIds || []);
        const isActive =
          state.currentRoute.view === "subject" && state.currentRoute.slug === subj.slug;
        return `
          <a href="#subject/${esc(subj.slug)}" class="nav-item ${isActive ? "active" : ""}" data-slug="${esc(subj.slug)}">
            <span class="nav-dot" style="background:${esc(subj.accentColor)}"></span>
            <div class="nav-subject-meta">
              <span class="nav-label">${esc(subj.shortName)}</span>
              <span class="nav-sublabel">${esc(subj.courseCode)} · ${stats.pct}%</span>
            </div>
            <span class="nav-count">${subj.totalQuestions}</span>
          </a>
        `;
      })
      .join("");
  }

  function refreshAllProgressCounters() {
    renderSidebar();
    // Also update subject header stats or unit progress bars if currently on a subject view
    if (state.currentRoute.view === "subject" && state.subjectCache[state.currentRoute.slug]) {
      const subj = state.subjectCache[state.currentRoute.slug];
      const allIds = subj.questions.map((q) => q.id);
      const stats = global.StudyStorage.getStatsForIds(allIds);
      const learnedEl = document.getElementById("subjLearnedStat");
      const bookmarkedEl = document.getElementById("subjBookmarkedStat");
      const pctEl = document.getElementById("subjProgressPct");
      const barEl = document.getElementById("subjProgressBar");

      if (learnedEl) learnedEl.textContent = `${stats.learnedCount} / ${stats.total}`;
      if (bookmarkedEl) bookmarkedEl.textContent = String(stats.bookmarkedCount);
      if (pctEl) pctEl.textContent = `${stats.pct}%`;
      if (barEl) barEl.style.width = `${stats.pct}%`;

      subj.units.forEach((u) => {
        const uStats = global.StudyStorage.getStatsForIds(u.questionIds || []);
        const uText = document.getElementById(`unitProgressText-${u.unitNumber}`);
        const uBar = document.getElementById(`unitProgressBar-${u.unitNumber}`);
        if (uText) uText.textContent = `${uStats.learnedCount}/${uStats.total} learned`;
        if (uBar) uBar.style.width = `${uStats.pct}%`;
      });
    }
  }

  /* ==================== HOME DASHBOARD ==================== */
  function renderHome() {
    const idx = state.index;
    const allIds = idx.subjects.flatMap((s) => s.questionIds || []);
    const overallStats = global.StudyStorage.getStatsForIds(allIds);
    const totalPapers = idx.subjects.reduce((acc, s) => acc + s.papersAnalyzed.length, 0);
    const totalRepeated = idx.subjects.reduce((acc, s) => acc + s.repeatedCount, 0);
    const totalMustDo = idx.subjects.reduce((acc, s) => acc + s.mustDoCount, 0);

    const subjectCardsHtml = idx.subjects
      .map((s) => {
        const stats = global.StudyStorage.getStatsForIds(s.questionIds || []);
        const sessionsHtml = s.papersAnalyzed
          .map((p) => `<span class="meta-chip">${esc(p.session)}</span>`)
          .join("");

        return `
          <article class="subject-card" style="--subject-accent:${esc(s.accentColor)}">
            <div class="subject-card-accent"></div>
            <div class="subject-card-body">
              <div class="subject-card-top">
                <span class="code-badge">${esc(s.courseCode)}</span>
                <span class="cat-badge">${esc(s.category || "MCA Sem 3")}</span>
              </div>
              <h2 class="subject-card-title">${esc(s.name)}</h2>
              <div class="subject-papers-row">${sessionsHtml}</div>

              <div class="subject-metrics">
                <div class="metric-box">
                  <span class="metric-val">${s.totalQuestions}</span>
                  <span class="metric-lbl">Unique Qs <small>(${s.totalRawQuestions} raw)</small></span>
                </div>
                <div class="metric-box metric-high">
                  <span class="metric-val">${s.mustDoCount}</span>
                  <span class="metric-lbl">Must Do</span>
                </div>
                <div class="metric-box metric-repeat">
                  <span class="metric-val">${s.repeatedCount}</span>
                  <span class="metric-lbl">Repeated 2+</span>
                </div>
              </div>

              <div class="subject-progress-wrap">
                <div class="subject-progress-head">
                  <span>Study Progress</span>
                  <span><strong>${stats.pct}%</strong> · ${stats.learnedCount}/${stats.total} learned${
                    stats.bookmarkedCount ? ` · ★ ${stats.bookmarkedCount}` : ""
                  }</span>
                </div>
                <div class="progress-track">
                  <div class="progress-fill" style="width:${stats.pct}%; background:${esc(s.accentColor)}"></div>
                </div>
              </div>

              <div class="subject-card-actions">
                <a href="#subject/${esc(s.slug)}" class="btn-primary">Ranked PYQs →</a>
                <a href="#subject/${esc(s.slug)}?mode=syllabus" class="btn-outline">Syllabus View</a>
              </div>
            </div>
          </article>
        `;
      })
      .join("");

    els.main.innerHTML = `
      <div class="container">
        <section class="hero-banner">
          <div class="hero-copy">
            <span class="eyebrow">${esc(idx.program)} · Static Exam Prep</span>
            <h1>Previous Year Question &amp; Syllabus Analysis</h1>
            <p class="hero-desc">
              Every official syllabus unit paired with semantically grouped PYQs, repetition frequency rankings,
              and structured exam-ready solutions. Progress saves locally in your browser.
            </p>
          </div>

          <div class="kpi-grid">
            <div class="kpi-card">
              <div class="kpi-num">${idx.totalSubjects}</div>
              <div class="kpi-label">Subjects &amp; ${totalPapers} Papers</div>
            </div>
            <div class="kpi-card">
              <div class="kpi-num">${idx.totalGroupedQuestions}</div>
              <div class="kpi-label">Grouped Concepts <small>(from ${idx.totalRawQuestions} Qs)</small></div>
            </div>
            <div class="kpi-card kpi-accent">
              <div class="kpi-num">${totalMustDo}</div>
              <div class="kpi-label">Must-Do Qs <small>(${totalRepeated} repeated 2+)</small></div>
            </div>
            <div class="kpi-card kpi-success">
              <div class="kpi-num">${overallStats.pct}%</div>
              <div class="kpi-label">Mastered <small>(${overallStats.learnedCount}/${overallStats.total})</small></div>
            </div>
          </div>
        </section>

        <section class="global-search-section">
          <div class="search-box-wrap">
            <span class="search-icon" aria-hidden="true">🔍</span>
            <input
              type="search"
              id="globalSearchInput"
              class="search-input"
              placeholder="Search any topic, algorithm, diagram, or PYQ across all 5 subjects (e.g., Dijkstra, Docker Compose, SQLite, Agile)..."
              autocomplete="off"
            />
            <button type="button" id="globalSearchClear" class="search-clear-btn" hidden>Clear</button>
          </div>
          <div id="globalSearchResults" class="global-search-results" hidden></div>
        </section>

        <section class="subjects-section">
          <div class="section-header">
            <h2>Your Subjects</h2>
            <div class="section-tools">
              <button type="button" class="btn-subtle-sm" id="restoreProgressBtn">Restore Backup JSON</button>
            </div>
          </div>
          <div class="subjects-grid">
            ${subjectCardsHtml}
          </div>
        </section>
      </div>
    `;

    bindHomeEvents();
  }

  function bindHomeEvents() {
    const searchInput = document.getElementById("globalSearchInput");
    const clearBtn = document.getElementById("globalSearchClear");
    const resultsBox = document.getElementById("globalSearchResults");
    const restoreBtn = document.getElementById("restoreProgressBtn");

    if (restoreBtn) {
      restoreBtn.addEventListener("click", () => els.importInput.click());
    }

    function runGlobalSearch() {
      const q = (searchInput.value || "").trim().toLowerCase();
      clearBtn.hidden = q.length === 0;
      if (q.length < 2) {
        resultsBox.hidden = true;
        resultsBox.innerHTML = "";
        return;
      }

      const matches = [];
      for (const subj of state.index.subjects) {
        for (const item of subj.searchIndex || []) {
          const hay = [
            item.question,
            ...(item.alternates || []),
            item.unitTitle,
            ...(item.topics || []),
            subj.name,
            subj.shortName,
          ]
            .join(" ")
            .toLowerCase();
          if (hay.includes(q)) {
            matches.push({ subj, item });
          }
        }
      }

      matches.sort((a, b) => b.item.importanceScore - a.item.importanceScore);
      resultsBox.hidden = false;

      if (!matches.length) {
        resultsBox.innerHTML = `<div class="search-empty">No questions or topics matched "<strong>${esc(q)}</strong>". Try another keyword.</div>`;
        return;
      }

      const topMatches = matches.slice(0, 18);
      resultsBox.innerHTML = `
        <div class="search-results-head">
          <span>Found <strong>${matches.length}</strong> match${matches.length === 1 ? "" : "es"}${
            matches.length > 18 ? " (showing top 18)" : ""
          }</span>
        </div>
        <div class="search-results-list">
          ${topMatches
            .map(
              ({ subj, item }) => `
            <a href="#subject/${esc(subj.slug)}?q=${esc(item.id)}" class="search-result-row">
              <div class="search-result-badges">
                <span class="subj-pill" style="--pill-color:${esc(subj.accentColor)}">${esc(subj.shortName)}</span>
                <span class="tier-pill tier-${esc(item.priorityTier.toLowerCase())}">${esc(item.priorityLabel)}</span>
                ${
                  item.repeatCount >= 2
                    ? `<span class="repeat-pill">Repeated ${item.repeatCount}x</span>`
                    : ""
                }
                <span class="unit-mini-tag">Unit ${item.unitNumber}</span>
              </div>
              <div class="search-result-q">${esc(item.question)}</div>
              <div class="search-result-sub">${esc(item.unitTitle)} · Rank #${item.rank} · Score ${item.importanceScore}/100</div>
            </a>
          `
            )
            .join("")}
        </div>
      `;
    }

    searchInput.addEventListener("input", runGlobalSearch);
    clearBtn.addEventListener("click", () => {
      searchInput.value = "";
      runGlobalSearch();
      searchInput.focus();
    });
  }

  /* ==================== SUBJECT PAGE ==================== */
  function getFilteredQuestions(subj) {
    const f = state.filters;
    const kw = f.search.trim().toLowerCase();

    const filtered = subj.questions.filter((q) => {
      if (f.tier !== "all" && q.priorityTier !== f.tier) return false;
      if (f.unit !== "all" && String(q.unitNumber) !== String(f.unit)) return false;
      if (f.repeatedOnly && q.repeatCount < 2) return false;
      if (f.bookmarkedOnly && !global.StudyStorage.isBookmarked(q.id)) return false;
      if (f.unlearnedOnly && global.StudyStorage.isLearned(q.id)) return false;
      if (kw) {
        const hay = [
          q.primaryQuestion,
          ...(q.alternatePhrasings || []),
          q.unitTitle,
          ...(q.topics || []),
          q.solution,
          q.examTip,
        ]
          .join(" ")
          .toLowerCase();
        if (!hay.includes(kw)) return false;
      }
      return true;
    });

    filtered.sort((a, b) => {
      if (f.sortBy === "repeats") {
        return b.repeatCount - a.repeatCount || b.importanceScore - a.importanceScore || a.rank - b.rank;
      }
      if (f.sortBy === "unit") {
        return a.unitNumber - b.unitNumber || b.importanceScore - a.importanceScore;
      }
      if (f.sortBy === "marks") {
        return b.marks - a.marks || b.importanceScore - a.importanceScore;
      }
      // Default: importance
      return b.importanceScore - a.importanceScore || b.repeatCount - a.repeatCount || a.rank - b.rank;
    });

    return filtered;
  }

  function buildQuestionCardHtml(q, subj, forceOpen) {
    const isLearned = global.StudyStorage.isLearned(q.id);
    const isBookmarked = global.StudyStorage.isBookmarked(q.id);
    const isOpen = forceOpen || state.allExpanded;

    const aiKey = getPreferredAiProvider();
    const aiLabel = AI_PROVIDERS[aiKey].label;

    const tierClass = `tier-${q.priorityTier.toLowerCase()}`;
    const repeatBadge =
      q.repeatCount >= 2
        ? `<span class="badge badge-repeat" title="Asked ${q.repeatCount} times across papers">🔥 Repeated ${q.repeatCount}x</span>`
        : `<span class="badge badge-single">Appeared 1x</span>`;

    const occTags = q.occurrences
      .map(
        (o) =>
          `<span class="session-tag" title="${esc(o.paper)} (${esc(o.examDate)})">${esc(
            o.session
          )} · ${esc(o.questionNumber)}</span>`
      )
      .join("");

    const altHtml =
      q.alternatePhrasings && q.alternatePhrasings.length > 0
        ? `
          <div class="alt-phrasings">
            <span class="alt-label">Also asked as:</span>
            <ul>
              ${q.alternatePhrasings.map((p) => `<li>${esc(p)}</li>`).join("")}
            </ul>
          </div>
        `
        : "";

    return `
      <article class="q-card ${isLearned ? "is-learned" : ""} ${isBookmarked ? "is-bookmarked" : ""} ${
        isOpen ? "is-open" : ""
      }" id="card-${esc(q.id)}" data-qid="${esc(q.id)}">
        <div class="q-card-main">
          <div class="q-meta-row">
            <span class="rank-badge">#${q.rank}</span>
            <span class="tier-pill ${tierClass}">${esc(q.priorityLabel)}</span>
            <span class="score-pill" title="Importance Score (1–100)">Score ${q.importanceScore}</span>
            ${repeatBadge}
            <span class="marks-badge">${q.marks} Marks</span>
            <span class="unit-badge">Unit ${q.unitNumber} · ${esc(q.unitTitle)}</span>
          </div>

          <h3 class="q-title" data-action="toggle-expand" role="button" tabindex="0" aria-expanded="${isOpen}">
            ${esc(q.primaryQuestion)}
          </h3>

          ${altHtml}

          <div class="q-footer-row">
            <div class="q-sessions">${occTags}</div>

            <div class="q-actions no-print">
              <button
                type="button"
                class="action-chip learned-btn ${isLearned ? "active" : ""}"
                data-action="toggle-learned"
                aria-pressed="${isLearned}"
              >
                <span class="check-box">${isLearned ? "✓" : ""}</span>
                <span>${isLearned ? "Learned" : "Mark Learned"}</span>
              </button>

              <button
                type="button"
                class="action-chip bookmark-btn ${isBookmarked ? "active" : ""}"
                data-action="toggle-bookmark"
                aria-pressed="${isBookmarked}"
                title="Bookmark for revision"
              >
                <span>${isBookmarked ? "★ Bookmarked" : "☆ Bookmark"}</span>
              </button>

              <button
                type="button"
                class="action-chip copy-q-btn"
                data-action="copy-question"
                aria-label="Copy question"
                title="Copy question to clipboard"
              >
                <svg class="copy-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                  <rect x="9" y="9" width="13" height="13" rx="2" ry="2"></rect>
                  <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path>
                </svg>
                <svg class="check-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                  <polyline points="20 6 9 17 4 12"></polyline>
                </svg>
                <span class="copy-label">Copy</span>
              </button>

              <div class="ai-split-wrap">
                <button
                  type="button"
                  class="action-chip ai-launch-btn"
                  data-action="ask-ai"
                  aria-label="Ask ${esc(aiLabel)}"
                  title="Ask ${esc(aiLabel)} with pre-filled exam prompt"
                >
                  <svg class="ai-sparkle-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                    <path d="M12 3l1.9 5.8a2 2 0 0 0 1.3 1.3L21 12l-5.8 1.9a2 2 0 0 0-1.3 1.3L12 21l-1.9-5.8a2 2 0 0 0-1.3-1.3L3 12l5.8-1.9a2 2 0 0 0 1.3-1.3L12 3z"></path>
                  </svg>
                  <span class="ai-btn-label">Ask ${esc(aiLabel)}</span>
                </button>
                <button
                  type="button"
                  class="action-chip ai-menu-toggle"
                  data-action="toggle-ai-menu"
                  aria-haspopup="menu"
                  aria-expanded="false"
                  aria-label="Choose AI provider"
                  title="Switch AI provider or copy prompt"
                >▾</button>
                <div class="ai-popover-menu" role="menu" hidden>
                  <button type="button" class="ai-menu-item ${aiKey === "chatgpt" ? "is-selected" : ""}" role="menuitem" data-action="ask-ai-provider" data-provider="chatgpt">
                    <span>ChatGPT</span>
                    <span class="ai-menu-check" aria-hidden="true">✓</span>
                  </button>
                  <button type="button" class="ai-menu-item ${aiKey === "claude" ? "is-selected" : ""}" role="menuitem" data-action="ask-ai-provider" data-provider="claude">
                    <span>Claude</span>
                    <span class="ai-menu-check" aria-hidden="true">✓</span>
                  </button>
                  <button type="button" class="ai-menu-item ${aiKey === "perplexity" ? "is-selected" : ""}" role="menuitem" data-action="ask-ai-provider" data-provider="perplexity">
                    <span>Perplexity</span>
                    <span class="ai-menu-check" aria-hidden="true">✓</span>
                  </button>
                  <div class="ai-menu-divider" role="separator"></div>
                  <button type="button" class="ai-menu-item" role="menuitem" data-action="copy-ai-prompt">
                    <span>Copy AI Prompt</span>
                  </button>
                </div>
              </div>

              <button
                type="button"
                class="btn-expand"
                data-action="toggle-expand"
                aria-expanded="${isOpen}"
              >
                <span class="expand-text">${isOpen ? "Hide Solution" : "View Solution"}</span>
                <span class="expand-chevron" aria-hidden="true">▾</span>
              </button>
            </div>
          </div>
        </div>

        <div class="q-solution-panel" ${isOpen ? "" : "hidden"}>
          <div class="q-solution-inner">
            <div class="solution-body" data-rendered="false"></div>
            ${
              q.examTip
                ? `
              <aside class="exam-tip-box">
                <div class="exam-tip-title">💡 Key Points to Remember / Exam Tip</div>
                <div class="exam-tip-body" data-tip-rendered="false"></div>
              </aside>
            `
                : ""
            }
          </div>
        </div>
      </article>
    `;
  }

  function hydrateSolutionIfOpen(cardEl, subj) {
    const panel = cardEl.querySelector(".q-solution-panel");
    if (!panel || panel.hidden) return;
    const bodyEl = panel.querySelector(".solution-body");
    if (!bodyEl || bodyEl.dataset.rendered === "true") return;

    const qid = cardEl.dataset.qid;
    const q = subj.questions.find((item) => item.id === qid);
    if (!q) return;

    global.SolutionRenderer.render(bodyEl, q.solution);
    bodyEl.dataset.rendered = "true";

    const tipEl = panel.querySelector(".exam-tip-body");
    if (tipEl && tipEl.dataset.tipRendered !== "true" && q.examTip) {
      global.SolutionRenderer.render(tipEl, q.examTip);
      tipEl.dataset.tipRendered = "true";
    }
  }

  function stopMockTimer() {
    if (state.mockPaper && state.mockPaper.timerId) {
      clearInterval(state.mockPaper.timerId);
      state.mockPaper.timerId = null;
      state.mockPaper.timerRunning = false;
    }
  }

  function formatExamTimer(totalSecs) {
    const s = Math.max(0, Math.floor(totalSecs));
    const hrs = Math.floor(s / 3600);
    const mins = Math.floor((s % 3600) / 60);
    const secs = s % 60;
    return `${String(hrs).padStart(2, "0")}:${String(mins).padStart(2, "0")}:${String(secs).padStart(2, "0")}`;
  }

  function generatePredictedPaper(subj) {
    stopMockTimer();
    const pool = [...subj.questions]
      .map((q) => ({
        q,
        weight: (q.importanceScore || 50) + (q.repeatCount || 1) * 18 + Math.random() * 24,
      }))
      .sort((a, b) => b.weight - a.weight)
      .map((entry) => entry.q);

    let cursor = 0;
    const takeNext = () => {
      if (pool.length === 0) return null;
      const picked = pool[cursor % pool.length];
      cursor += 1;
      return picked;
    };

    const sections = [];
    for (let qNum = 1; qNum <= 5; qNum += 1) {
      sections.push({
        qNum,
        partA: { slotKey: `q${qNum}-a`, label: "a)", marks: 7, question: takeNext() },
        partB: { slotKey: `q${qNum}-b`, label: "b)", marks: 7, question: takeNext() },
        partOr: { slotKey: `q${qNum}-or`, label: "b)", marks: 7, question: takeNext(), isOr: true },
      });
    }

    state.mockPaper = {
      slug: subj.slug,
      sections,
      nailedKeys: new Set(),
      timerSeconds: 9000, // 2h 30m
      timerRunning: false,
      timerId: null,
    };
  }

  function calcMockScore(mock) {
    if (!mock) return 0;
    let total = 0;
    for (const sec of mock.sections) {
      if (mock.nailedKeys.has(sec.partA.slotKey)) total += sec.partA.marks;
      const bScore = mock.nailedKeys.has(sec.partB.slotKey) ? sec.partB.marks : 0;
      const orScore = mock.nailedKeys.has(sec.partOr.slotKey) ? sec.partOr.marks : 0;
      total += Math.max(bScore, orScore);
    }
    return total;
  }

  function renderMockSlotHtml(slot, subj, mock) {
    const q = slot.question;
    if (!q) return "";
    const isNailed = mock.nailedKeys.has(slot.slotKey);
    const repeatTag =
      q.repeatCount >= 2
        ? `<span class="mock-pill mock-pill-hot">🔥 ${q.repeatCount}x PYQ</span>`
        : "";

    return `
      <div class="mock-slot ${isNailed ? "is-nailed" : ""}" data-slot-key="${esc(slot.slotKey)}" data-qid="${esc(q.id)}">
        <div class="mock-slot-top">
          <div class="mock-slot-label-col">
            <span class="mock-slot-code">${esc(slot.label)}</span>
          </div>
          <div class="mock-slot-body">
            <div class="mock-slot-question">${esc(q.primaryQuestion)}</div>
            <div class="mock-slot-meta">
              <span class="mock-pill">Unit ${q.unitNumber}</span>
              <span class="mock-pill">Score ${q.importanceScore}</span>
              ${repeatTag}
              <span class="mock-marks">[${slot.marks} Marks]</span>
            </div>
            <div class="mock-slot-actions no-print">
              <button
                type="button"
                class="action-chip mock-nail-btn ${isNailed ? "active" : ""}"
                data-mock-action="toggle-nailed"
                aria-pressed="${isNailed}"
              >
                <span>${isNailed ? "✓ Nailed It" : "○ Self-Check"}</span>
              </button>
              <button
                type="button"
                class="action-chip"
                data-mock-action="toggle-solution"
                aria-expanded="false"
              >
                <span class="mock-sol-btn-text">View Solution</span>
              </button>
              <button
                type="button"
                class="action-chip"
                data-mock-action="copy-slot"
                title="Copy question"
              >
                <span>Copy</span>
              </button>
              <button
                type="button"
                class="action-chip"
                data-mock-action="ask-ai-slot"
                title="Ask ${esc(AI_PROVIDERS[getPreferredAiProvider()].label)}"
              >
                <span>✨ Ask AI</span>
              </button>
            </div>
            <div class="mock-solution-drawer" hidden>
              <div class="solution-body" data-rendered="false"></div>
            </div>
          </div>
        </div>
      </div>
    `;
  }

  function renderMockPaperView(subj, container) {
    if (!state.mockPaper || state.mockPaper.slug !== subj.slug) {
      generatePredictedPaper(subj);
    }
    const mock = state.mockPaper;
    const score = calcMockScore(mock);
    const pct = Math.round((score / 70) * 100);

    const sectionsHtml = mock.sections
      .map(
        (sec) => `
          <div class="mock-q-block">
            <div class="mock-q-heading">
              <span>Q.${sec.qNum}</span>
              <span class="mock-q-total">14 Marks</span>
            </div>
            ${renderMockSlotHtml(sec.partA, subj, mock)}
            ${renderMockSlotHtml(sec.partB, subj, mock)}
            <div class="mock-or-divider"><span>OR</span></div>
            ${renderMockSlotHtml(sec.partOr, subj, mock)}
          </div>
        `
      )
      .join("");

    container.innerHTML = `
      <div class="mock-sim-wrap">
        <div class="mock-toolbar no-print">
          <div class="mock-timer-box">
            <span class="mock-timer-label">Exam Timer</span>
            <strong class="mock-timer-clock" id="mockTimerDisplay">${formatExamTimer(mock.timerSeconds)}</strong>
            <div class="mock-timer-btns">
              <button type="button" class="btn-outline mock-sm-btn" id="mockTimerToggleBtn">
                ${mock.timerRunning ? "⏸ Pause" : "▶ Start"}
              </button>
              <button type="button" class="btn-subtle-sm" id="mockTimerResetBtn">↺ Reset</button>
            </div>
          </div>

          <div class="mock-score-box">
            <div class="mock-score-head">
              <span>Self-Score</span>
              <strong id="mockScoreText">${score} / 70 Marks (${pct}%)</strong>
            </div>
            <div class="progress-track progress-track-sm">
              <div class="progress-fill" id="mockScoreBar" style="width:${pct}%; background:${esc(subj.accentColor)}"></div>
            </div>
          </div>

          <div class="mock-toolbar-actions">
            <button type="button" class="btn-outline mock-sm-btn" id="mockRegenerateBtn">🎲 Regenerate Paper</button>
            <button type="button" class="btn-primary mock-sm-btn" id="mockSyncLearnedBtn">✓ Mark Nailed as Learned</button>
          </div>
        </div>

        <article class="mock-paper-sheet">
          <header class="mock-paper-header">
            <div class="mock-uni-line">GUJARAT TECHNOLOGICAL UNIVERSITY · PREDICTED PAPER SIMULATOR</div>
            <h2>${esc(subj.name)} (${esc(subj.courseCode)})</h2>
            <div class="mock-paper-meta-row">
              <span>Semester: ${esc(subj.semester)}</span>
              <span>Time: 2 Hours 30 Minutes</span>
              <span>Total Marks: 70</span>
            </div>
            <p class="mock-instructions">
              <strong>Instructions:</strong> Attempt all five questions. Figures to the right indicate full marks.
              Questions are weighted by GTU PYQ importance &amp; repetition frequency.
            </p>
          </header>

          <div class="mock-sections-list">
            ${sectionsHtml}
          </div>
        </article>
      </div>
    `;

    bindMockPaperEvents(subj, container);
  }

  function bindMockPaperEvents(subj, container) {
    const timerDisplay = document.getElementById("mockTimerDisplay");
    const timerToggleBtn = document.getElementById("mockTimerToggleBtn");
    const timerResetBtn = document.getElementById("mockTimerResetBtn");
    const regenBtn = document.getElementById("mockRegenerateBtn");
    const syncBtn = document.getElementById("mockSyncLearnedBtn");

    function updateScoreUI() {
      const score = calcMockScore(state.mockPaper);
      const pct = Math.round((score / 70) * 100);
      const scoreText = document.getElementById("mockScoreText");
      const scoreBar = document.getElementById("mockScoreBar");
      if (scoreText) scoreText.textContent = `${score} / 70 Marks (${pct}%)`;
      if (scoreBar) scoreBar.style.width = `${pct}%`;
    }

    if (timerToggleBtn) {
      timerToggleBtn.addEventListener("click", () => {
        const mock = state.mockPaper;
        if (!mock) return;
        if (mock.timerRunning) {
          stopMockTimer();
          timerToggleBtn.textContent = "▶ Start";
        } else {
          mock.timerRunning = true;
          timerToggleBtn.textContent = "⏸ Pause";
          mock.timerId = setInterval(() => {
            if (!state.mockPaper || !state.mockPaper.timerRunning) return;
            state.mockPaper.timerSeconds = Math.max(0, state.mockPaper.timerSeconds - 1);
            if (timerDisplay) {
              timerDisplay.textContent = formatExamTimer(state.mockPaper.timerSeconds);
            }
            if (state.mockPaper.timerSeconds === 0) {
              stopMockTimer();
              if (timerToggleBtn) timerToggleBtn.textContent = "▶ Start";
              showToast("Time's up! Review and grade your paper.");
            }
          }, 1000);
        }
      });
    }

    if (timerResetBtn) {
      timerResetBtn.addEventListener("click", () => {
        stopMockTimer();
        if (state.mockPaper) state.mockPaper.timerSeconds = 9000;
        if (timerDisplay) timerDisplay.textContent = formatExamTimer(9000);
        if (timerToggleBtn) timerToggleBtn.textContent = "▶ Start";
      });
    }

    if (regenBtn) {
      regenBtn.addEventListener("click", () => {
        generatePredictedPaper(subj);
        renderMockPaperView(subj, container);
        showToast("Generated a fresh GTU predicted paper!");
      });
    }

    if (syncBtn) {
      syncBtn.addEventListener("click", () => {
        const mock = state.mockPaper;
        if (!mock || mock.nailedKeys.size === 0) {
          showToast("Check off at least one question with 'Nailed It' first.");
          return;
        }
        let synced = 0;
        for (const sec of mock.sections) {
          for (const part of [sec.partA, sec.partB, sec.partOr]) {
            if (mock.nailedKeys.has(part.slotKey) && part.question) {
              if (!global.StudyStorage.isLearned(part.question.id)) {
                global.StudyStorage.toggleLearned(part.question.id);
                synced += 1;
              }
            }
          }
        }
        refreshAllProgressCounters();
        showToast(
          synced > 0
            ? `Marked ${synced} nailed question${synced === 1 ? "" : "s"} as Learned!`
            : "All nailed questions are already marked Learned."
        );
      });
    }

    const wrap = container.querySelector(".mock-sim-wrap");
    if (!wrap) return;
    wrap.addEventListener("click", (evt) => {
      const btn = evt.target.closest("[data-mock-action]");
      if (!btn) return;
      const slotEl = btn.closest(".mock-slot");
      if (!slotEl) return;
      const slotKey = slotEl.dataset.slotKey;
      const qid = slotEl.dataset.qid;
      const action = btn.dataset.mockAction;
      const qObj = subj.questions.find((item) => item.id === qid);

      if (action === "toggle-nailed") {
        const mock = state.mockPaper;
        if (!mock) return;
        const willNail = !mock.nailedKeys.has(slotKey);
        if (willNail) mock.nailedKeys.add(slotKey);
        else mock.nailedKeys.delete(slotKey);
        slotEl.classList.toggle("is-nailed", willNail);
        btn.classList.toggle("active", willNail);
        btn.setAttribute("aria-pressed", String(willNail));
        btn.querySelector("span").textContent = willNail ? "✓ Nailed It" : "○ Self-Check";
        updateScoreUI();
      } else if (action === "toggle-solution") {
        const drawer = slotEl.querySelector(".mock-solution-drawer");
        if (!drawer) return;
        const willOpen = drawer.hidden;
        drawer.hidden = !willOpen;
        btn.setAttribute("aria-expanded", String(willOpen));
        btn.querySelector(".mock-sol-btn-text").textContent = willOpen ? "Hide Solution" : "View Solution";
        if (willOpen && qObj) {
          const bodyEl = drawer.querySelector(".solution-body");
          if (bodyEl && bodyEl.dataset.rendered !== "true") {
            global.SolutionRenderer.render(bodyEl, qObj.solution);
            bodyEl.dataset.rendered = "true";
          }
        }
      } else if (action === "copy-slot" && qObj) {
        copyToClipboard(qObj.primaryQuestion)
          .then(() => showToast("Question copied to clipboard"))
          .catch(() => showToast("Could not copy question"));
      } else if (action === "ask-ai-slot" && qObj) {
        const providerKey = getPreferredAiProvider();
        const url = AI_PROVIDERS[providerKey].buildUrl(buildAiPrompt(qObj, subj));
        window.open(url, "_blank", "noopener,noreferrer");
      }
    });
  }

  function renderQuestionsList(subj, targetQId) {
    const container = document.getElementById("subjectQuestionsContainer");
    const countLabel = document.getElementById("filterCountLabel");
    if (!container) return;

    const searchSortGroup = document.querySelector(".search-sort-group");
    const filterChipsRow = document.querySelector(".filter-chips-row");
    const isMock = state.studyMode === "mock";
    if (searchSortGroup) searchSortGroup.hidden = isMock;
    if (filterChipsRow) filterChipsRow.hidden = isMock;

    if (isMock) {
      renderMockPaperView(subj, container);
      return;
    }

    const filtered = getFilteredQuestions(subj);
    if (countLabel) {
      countLabel.textContent = `Showing ${filtered.length} of ${subj.questions.length} questions`;
    }

    if (state.studyMode === "ranked") {
      if (filtered.length === 0) {
        container.innerHTML = `
          <div class="empty-filter-state">
            <p>No questions match your current filters.</p>
            <button type="button" class="btn-outline" id="emptyResetFiltersBtn">Reset All Filters</button>
          </div>
        `;
        const resetBtn = document.getElementById("emptyResetFiltersBtn");
        if (resetBtn) resetBtn.addEventListener("click", () => resetSubjectFilters(subj));
        return;
      }

      container.innerHTML = `<div class="questions-stack">${filtered
        .map((q) => buildQuestionCardHtml(q, subj, q.id === targetQId))
        .join("")}</div>`;
    } else {
      // Syllabus-Wise View
      const filteredIds = new Set(filtered.map((q) => q.id));
      const selectedUnit = state.filters.unit;
      const unitsToShow =
        selectedUnit === "all"
          ? subj.units
          : subj.units.filter((u) => String(u.unitNumber) === String(selectedUnit));

      container.innerHTML = unitsToShow
        .map((u) => {
          const uStats = global.StudyStorage.getStatsForIds(u.questionIds || []);
          const unitQuestions = filtered.filter((q) => q.unitNumber === u.unitNumber);
          // Hide empty units only when search/filter is actively filtering things down
          const hasActiveFilter =
            state.filters.search.trim() !== "" ||
            state.filters.tier !== "all" ||
            state.filters.repeatedOnly ||
            state.filters.bookmarkedOnly ||
            state.filters.unlearnedOnly;

          if (hasActiveFilter && unitQuestions.length === 0) return "";

          const topicPills = (u.topics || [])
            .map(
              (t) =>
                `<button type="button" class="topic-pill" data-topic="${esc(t)}" title="Filter by topic">${esc(
                  t
                )}</button>`
            )
            .join("");

          return `
            <section class="syllabus-unit-block" id="unit-block-${u.unitNumber}">
              <div class="syllabus-unit-header">
                <div class="unit-title-group">
                  <span class="unit-num-pill">Unit ${u.unitNumber}</span>
                  <div>
                    <h2 class="unit-heading">${esc(u.title)}</h2>
                    <div class="unit-meta-line">
                      ${u.hours != null ? `<span>${u.hours} Hours</span>` : ""}
                      ${u.weightage != null ? `<span>${u.weightage}% Weightage</span>` : ""}
                      ${u.labOnly ? `<span class="lab-badge">Lab Implementation Only</span>` : ""}
                      <span>${(u.questionIds || []).length} PYQ${
                        (u.questionIds || []).length === 1 ? "" : "s"
                      }</span>
                    </div>
                  </div>
                </div>
                ${
                  (u.questionIds || []).length > 0
                    ? `
                  <div class="unit-progress-box">
                    <span id="unitProgressText-${u.unitNumber}">${uStats.learnedCount}/${uStats.total} learned</span>
                    <div class="progress-track progress-track-sm">
                      <div class="progress-fill" id="unitProgressBar-${u.unitNumber}" style="width:${uStats.pct}%; background:${esc(
                        subj.accentColor
                      )}"></div>
                    </div>
                  </div>
                `
                    : ""
                }
              </div>

              ${topicPills ? `<div class="unit-topics-row">${topicPills}</div>` : ""}

              <div class="unit-questions-wrap">
                ${
                  unitQuestions.length > 0
                    ? unitQuestions
                        .map((q) => buildQuestionCardHtml(q, subj, q.id === targetQId))
                        .join("")
                    : `<div class="unit-empty-note">${
                        u.labOnly
                          ? "This unit is marked as Lab Implementation Only in the GTU syllabus (no theory PYQs)."
                          : "No theory PYQs recorded from the analyzed papers for this unit yet."
                      }</div>`
                }
              </div>
            </section>
          `;
        })
        .join("");

      if (!container.innerHTML.trim()) {
        container.innerHTML = `
          <div class="empty-filter-state">
            <p>No syllabus units contain questions matching your current filters.</p>
            <button type="button" class="btn-outline" id="emptyResetFiltersBtn">Reset All Filters</button>
          </div>
        `;
        const resetBtn = document.getElementById("emptyResetFiltersBtn");
        if (resetBtn) resetBtn.addEventListener("click", () => resetSubjectFilters(subj));
      }
    }

    // Hydrate any initially open cards (e.g., deep link ?q=... or Show All Solutions active)
    container.querySelectorAll(".q-card.is-open").forEach((card) => {
      hydrateSolutionIfOpen(card, subj);
    });

    if (targetQId) {
      const targetCard = document.getElementById(`card-${targetQId}`);
      if (targetCard) {
        requestAnimationFrame(() => {
          targetCard.scrollIntoView({ behavior: "smooth", block: "center" });
          targetCard.classList.add("highlight-pulse");
          setTimeout(() => targetCard.classList.remove("highlight-pulse"), 2200);
        });
      }
    }
  }

  function resetSubjectFilters(subj) {
    state.filters = {
      search: "",
      sortBy: "importance",
      tier: "all",
      unit: "all",
      repeatedOnly: false,
      bookmarkedOnly: false,
      unlearnedOnly: false,
    };
    const searchEl = document.getElementById("subjectSearchInput");
    const sortEl = document.getElementById("sortSelect");
    const unitEl = document.getElementById("unitSelect");
    if (searchEl) searchEl.value = "";
    if (sortEl) sortEl.value = "importance";
    if (unitEl) unitEl.value = "all";

    document.querySelectorAll("[data-tier]").forEach((btn) => {
      btn.classList.toggle("active", btn.dataset.tier === "all");
    });
    ["toggleRepeatedBtn", "toggleBookmarkedBtn", "toggleUnlearnedBtn"].forEach((id) => {
      const b = document.getElementById(id);
      if (b) b.classList.remove("active");
    });

    renderQuestionsList(subj);
  }

  async function renderSubjectView(slug, query) {
    els.main.innerHTML = `
      <div class="loading-state">
        <div class="spinner"></div>
        <p>Loading ${esc(slug.toUpperCase())} syllabus &amp; solutions…</p>
      </div>
    `;

    let subj;
    try {
      subj = await loadSubject(slug);
    } catch (err) {
      els.main.innerHTML = `
        <div class="container">
          <div class="empty-filter-state">
            <h2>Subject Not Found</h2>
            <p>Could not load data for <code>${esc(slug)}</code>.</p>
            <a href="#/" class="btn-primary">← Back to Dashboard</a>
          </div>
        </div>
      `;
      return;
    }

    if (query.mode === "syllabus") {
      state.studyMode = "syllabus";
    } else if (!query.q) {
      state.studyMode = "ranked";
    }
    state.allExpanded = false;
    state.filters = {
      search: "",
      sortBy: "importance",
      tier: "all",
      unit: "all",
      repeatedOnly: false,
      bookmarkedOnly: false,
      unlearnedOnly: false,
    };

    const allIds = subj.questions.map((q) => q.id);
    const stats = global.StudyStorage.getStatsForIds(allIds);
    const highCount = subj.questions.filter((q) => q.priorityTier === "High").length;
    const medCount = subj.questions.filter((q) => q.priorityTier === "Medium").length;
    const lowCount = subj.questions.filter((q) => q.priorityTier === "Low").length;
    const rawCount = subj.papers.reduce((sum, p) => sum + p.questionCount, 0);

    const papersSummary = subj.papers
      .map(
        (p) =>
          `<span class="paper-pill">${esc(p.session)} <small>(${esc(p.examDate)})</small></span>`
      )
      .join("");

    const coHtml = (subj.courseOutcomes || [])
      .map(
        (co) =>
          `<li><strong>${esc(co.id)}</strong> <span class="rbt-tag">${esc(co.rbt)}</span> — ${esc(
            co.statement
          )}</li>`
      )
      .join("");
    const booksHtml = (subj.referenceBooks || [])
      .map((b) => `<li>${esc(b)}</li>`)
      .join("");

    els.main.innerHTML = `
      <div class="container" style="--subject-accent:${esc(subj.accentColor)}">
        <div class="breadcrumb no-print">
          <a href="#/">← Dashboard</a>
          <span>/</span>
          <span>${esc(subj.shortName)} (${esc(subj.courseCode)})</span>
        </div>

        <header class="subject-hero">
          <div class="subject-hero-top">
            <div>
              <div class="subject-hero-badges">
                <span class="code-badge">${esc(subj.courseCode)}</span>
                <span class="cat-badge">${esc(subj.category)} · Sem ${esc(subj.semester)}</span>
                <span class="cat-badge">w.e.f. ${esc(subj.academicYear)}</span>
              </div>
              <h1>${esc(subj.name)}</h1>
              <div class="papers-list-row">
                <span class="papers-lbl">Papers Analyzed (${subj.papers.length}):</span>
                ${papersSummary}
                <span class="papers-lbl">· ${rawCount} raw Qs → ${subj.questions.length} grouped concepts</span>
              </div>
            </div>

            <div class="hero-actions no-print">
              <button type="button" class="btn-outline" id="toggleAllSolutionsBtn">
                Show All Solutions
              </button>
              <button type="button" class="btn-primary" id="printCheatSheetBtn">
                🖨 Print Cheat Sheet
              </button>
            </div>
          </div>

          <div class="subject-stats-bar">
            <div class="stat-pill-group">
              <span class="tier-pill tier-high">Must Do: ${highCount}</span>
              <span class="tier-pill tier-medium">Important: ${medCount}</span>
              <span class="tier-pill tier-low">Good to Know: ${lowCount}</span>
            </div>

            <div class="subject-progress-summary">
              <span>Learned: <strong id="subjLearnedStat">${stats.learnedCount} / ${stats.total}</strong></span>
              <span>Bookmarked: <strong id="subjBookmarkedStat">${stats.bookmarkedCount}</strong></span>
              <div class="progress-track progress-track-inline">
                <div class="progress-fill" id="subjProgressBar" style="width:${stats.pct}%; background:${esc(
                  subj.accentColor
                )}"></div>
              </div>
              <strong id="subjProgressPct">${stats.pct}%</strong>
            </div>
          </div>

          <details class="syllabus-info-drawer no-print">
            <summary>Official Course Outcomes &amp; Reference Books (${esc(subj.syllabusFile || "Syllabus")})</summary>
            <div class="drawer-grid">
              <div>
                <h4>Course Outcomes</h4>
                <ul>${coHtml || "<li>Not listed</li>"}</ul>
              </div>
              <div>
                <h4>Reference Books</h4>
                <ul>${booksHtml || "<li>Not listed</li>"}</ul>
              </div>
            </div>
          </details>
        </header>

        <!-- Study Mode Switcher + Filter Toolbar -->
        <section class="controls-bar no-print">
          <div class="controls-top-row">
            <div class="mode-tabs" role="tablist" aria-label="Study mode">
              <button
                type="button"
                role="tab"
                class="mode-tab ${state.studyMode === "ranked" ? "active" : ""}"
                data-mode="ranked"
                aria-selected="${state.studyMode === "ranked"}"
              >
                🏆 Ranked PYQ View
              </button>
              <button
                type="button"
                role="tab"
                class="mode-tab ${state.studyMode === "syllabus" ? "active" : ""}"
                data-mode="syllabus"
                aria-selected="${state.studyMode === "syllabus"}"
              >
                📚 Syllabus-Wise View
              </button>
              <button
                type="button"
                role="tab"
                class="mode-tab ${state.studyMode === "mock" ? "active" : ""}"
                data-mode="mock"
                aria-selected="${state.studyMode === "mock"}"
              >
                📝 Predicted Paper
              </button>
            </div>

            <div class="search-sort-group">
              <div class="subject-search-wrap">
                <span class="search-icon-sm" aria-hidden="true">🔍</span>
                <input
                  type="search"
                  id="subjectSearchInput"
                  class="input-control"
                  placeholder="Filter by keyword, topic, or solution…"
                />
              </div>

              <select id="sortSelect" class="input-control" aria-label="Sort questions">
                <option value="importance">Sort: Highest Importance</option>
                <option value="repeats">Sort: Most Repeated</option>
                <option value="unit">Sort: Unit Order</option>
                <option value="marks">Sort: Highest Marks</option>
              </select>

              <select id="unitSelect" class="input-control" aria-label="Filter by Unit">
                <option value="all">All Units (${subj.units.length})</option>
                ${subj.units
                  .map(
                    (u) =>
                      `<option value="${u.unitNumber}">Unit ${u.unitNumber}: ${esc(
                        u.title.slice(0, 40)
                      )}${u.title.length > 40 ? "…" : ""}</option>`
                  )
                  .join("")}
              </select>
            </div>
          </div>

          <div class="filter-chips-row">
            <div class="chip-group" role="group" aria-label="Priority filter">
              <button type="button" class="filter-chip active" data-tier="all">All Tiers</button>
              <button type="button" class="filter-chip" data-tier="High">Must Do / High</button>
              <button type="button" class="filter-chip" data-tier="Medium">Important / Med</button>
              <button type="button" class="filter-chip" data-tier="Low">Good to Know / Low</button>
            </div>

            <div class="chip-group">
              <button type="button" class="filter-chip" id="toggleRepeatedBtn">🔥 Repeated 2+</button>
              <button type="button" class="filter-chip" id="toggleBookmarkedBtn">★ Bookmarked</button>
              <button type="button" class="filter-chip" id="toggleUnlearnedBtn">○ Not Yet Studied</button>
            </div>

            <span class="filter-count-label" id="filterCountLabel"></span>
          </div>
        </section>

        <section id="subjectQuestionsContainer" class="subject-questions-container"></section>
      </div>
    `;

    bindSubjectEvents(subj);
    renderQuestionsList(subj, query.q || null);
  }

  function bindSubjectEvents(subj) {
    // Mode tabs
    document.querySelectorAll(".mode-tab").forEach((tab) => {
      tab.addEventListener("click", () => {
        state.studyMode = tab.dataset.mode;
        document.querySelectorAll(".mode-tab").forEach((t) => {
          const active = t.dataset.mode === state.studyMode;
          t.classList.toggle("active", active);
          t.setAttribute("aria-selected", String(active));
        });
        renderQuestionsList(subj);
      });
    });

    // Search, Sort, Unit dropdowns
    const searchInput = document.getElementById("subjectSearchInput");
    const sortSelect = document.getElementById("sortSelect");
    const unitSelect = document.getElementById("unitSelect");

    searchInput.addEventListener("input", () => {
      state.filters.search = searchInput.value;
      renderQuestionsList(subj);
    });
    sortSelect.addEventListener("change", () => {
      state.filters.sortBy = sortSelect.value;
      renderQuestionsList(subj);
    });
    unitSelect.addEventListener("change", () => {
      state.filters.unit = unitSelect.value;
      renderQuestionsList(subj);
    });

    // Priority tier chips
    document.querySelectorAll(".filter-chip[data-tier]").forEach((chip) => {
      chip.addEventListener("click", () => {
        state.filters.tier = chip.dataset.tier;
        document.querySelectorAll(".filter-chip[data-tier]").forEach((c) => {
          c.classList.toggle("active", c.dataset.tier === state.filters.tier);
        });
        renderQuestionsList(subj);
      });
    });

    // Toggle filter chips
    const repBtn = document.getElementById("toggleRepeatedBtn");
    const bmkBtn = document.getElementById("toggleBookmarkedBtn");
    const unlBtn = document.getElementById("toggleUnlearnedBtn");

    repBtn.addEventListener("click", () => {
      state.filters.repeatedOnly = !state.filters.repeatedOnly;
      repBtn.classList.toggle("active", state.filters.repeatedOnly);
      renderQuestionsList(subj);
    });
    bmkBtn.addEventListener("click", () => {
      state.filters.bookmarkedOnly = !state.filters.bookmarkedOnly;
      bmkBtn.classList.toggle("active", state.filters.bookmarkedOnly);
      renderQuestionsList(subj);
    });
    unlBtn.addEventListener("click", () => {
      state.filters.unlearnedOnly = !state.filters.unlearnedOnly;
      unlBtn.classList.toggle("active", state.filters.unlearnedOnly);
      renderQuestionsList(subj);
    });

    // Show / Hide All Solutions button
    const toggleAllBtn = document.getElementById("toggleAllSolutionsBtn");
    toggleAllBtn.addEventListener("click", () => {
      state.allExpanded = !state.allExpanded;
      toggleAllBtn.textContent = state.allExpanded ? "Hide All Solutions" : "Show All Solutions";
      document.querySelectorAll(".q-card").forEach((card) => {
        setCardExpanded(card, state.allExpanded, subj);
      });
    });

    // Print Cheat Sheet button
    const printBtn = document.getElementById("printCheatSheetBtn");
    printBtn.addEventListener("click", () => {
      // Ensure every currently visible card has its solution rendered & open for printing
      document.querySelectorAll(".q-card").forEach((card) => {
        setCardExpanded(card, true, subj);
      });
      state.allExpanded = true;
      toggleAllBtn.textContent = "Hide All Solutions";
      setTimeout(() => window.print(), 100);
    });

    // Event delegation on Question Cards & Topic Pills
    const container = document.getElementById("subjectQuestionsContainer");
    container.addEventListener("click", (evt) => {
      const topicPill = evt.target.closest(".topic-pill");
      if (topicPill) {
        const topic = topicPill.dataset.topic || "";
        searchInput.value = topic;
        state.filters.search = topic;
        renderQuestionsList(subj);
        return;
      }

      const actionTarget = evt.target.closest("[data-action]");
      if (!actionTarget) return;
      const card = actionTarget.closest(".q-card");
      if (!card) return;
      const qid = card.dataset.qid;
      const action = actionTarget.dataset.action;

      if (action === "toggle-expand") {
        const nextOpen = !card.classList.contains("is-open");
        setCardExpanded(card, nextOpen, subj);
      } else if (action === "toggle-learned") {
        const learned = global.StudyStorage.toggleLearned(qid);
        card.classList.toggle("is-learned", learned);
        actionTarget.classList.toggle("active", learned);
        actionTarget.setAttribute("aria-pressed", String(learned));
        actionTarget.querySelector(".check-box").textContent = learned ? "✓" : "";
        actionTarget.querySelector("span:last-child").textContent = learned ? "Learned" : "Mark Learned";
        refreshAllProgressCounters();
      } else if (action === "toggle-bookmark") {
        const bookmarked = global.StudyStorage.toggleBookmark(qid);
        card.classList.toggle("is-bookmarked", bookmarked);
        actionTarget.classList.toggle("active", bookmarked);
        actionTarget.setAttribute("aria-pressed", String(bookmarked));
        actionTarget.querySelector("span").textContent = bookmarked ? "★ Bookmarked" : "☆ Bookmark";
        refreshAllProgressCounters();
      } else if (action === "copy-question") {
        const qObj = subj.questions.find((item) => item.id === qid);
        const questionText = qObj
          ? qObj.primaryQuestion
          : (card.querySelector(".q-title")?.textContent || "").trim();
        if (!questionText) return;

        copyToClipboard(questionText)
          .then(() => {
            actionTarget.classList.add("is-copied");
            actionTarget.setAttribute("aria-label", "Copied to clipboard");
            const label = actionTarget.querySelector(".copy-label");
            if (label) label.textContent = "Copied!";
            clearTimeout(actionTarget._copyTimer);
            actionTarget._copyTimer = setTimeout(() => {
              actionTarget.classList.remove("is-copied");
              actionTarget.setAttribute("aria-label", "Copy question");
              if (label) label.textContent = "Copy";
            }, 1800);
            showToast("Question copied to clipboard");
          })
          .catch(() => {
            showToast("Could not copy question");
          });
      } else if (action === "ask-ai") {
        const qObj = subj.questions.find((item) => item.id === qid);
        if (!qObj) return;
        const providerKey = getPreferredAiProvider();
        const url = AI_PROVIDERS[providerKey].buildUrl(buildAiPrompt(qObj, subj));
        window.open(url, "_blank", "noopener,noreferrer");
      } else if (action === "toggle-ai-menu") {
        const wrap = actionTarget.closest(".ai-split-wrap");
        if (!wrap) return;
        const menu = wrap.querySelector(".ai-popover-menu");
        if (!menu) return;
        const willOpen = menu.hidden;
        closeAllAiMenus(wrap);
        menu.hidden = !willOpen;
        actionTarget.setAttribute("aria-expanded", String(willOpen));
      } else if (action === "ask-ai-provider") {
        const providerKey = actionTarget.dataset.provider;
        if (!providerKey || !AI_PROVIDERS[providerKey]) return;
        setPreferredAiProvider(providerKey);
        syncAiProviderButtons(providerKey);
        closeAllAiMenus();
        const qObj = subj.questions.find((item) => item.id === qid);
        if (!qObj) return;
        const url = AI_PROVIDERS[providerKey].buildUrl(buildAiPrompt(qObj, subj));
        window.open(url, "_blank", "noopener,noreferrer");
      } else if (action === "copy-ai-prompt") {
        closeAllAiMenus();
        const qObj = subj.questions.find((item) => item.id === qid);
        if (!qObj) return;
        copyToClipboard(buildAiPrompt(qObj, subj))
          .then(() => showToast("Exam AI prompt copied to clipboard"))
          .catch(() => showToast("Could not copy prompt"));
      }
    });

    // Keyboard accessibility (Enter/Space on question title)
    container.addEventListener("keydown", (evt) => {
      if ((evt.key === "Enter" || evt.key === " ") && evt.target.dataset.action === "toggle-expand") {
        evt.preventDefault();
        const card = evt.target.closest(".q-card");
        if (card) setCardExpanded(card, !card.classList.contains("is-open"), subj);
      }
    });
  }

  function setCardExpanded(cardEl, open, subj) {
    const panel = cardEl.querySelector(".q-solution-panel");
    const btn = cardEl.querySelector(".btn-expand");
    const title = cardEl.querySelector(".q-title");
    if (!panel) return;

    cardEl.classList.toggle("is-open", open);
    panel.hidden = !open;
    if (btn) {
      btn.setAttribute("aria-expanded", String(open));
      const label = btn.querySelector(".expand-text");
      if (label) label.textContent = open ? "Hide Solution" : "View Solution";
    }
    if (title) title.setAttribute("aria-expanded", String(open));

    if (open) {
      hydrateSolutionIfOpen(cardEl, subj);
    }
  }

  /* ==================== ROUTING & INIT ==================== */
  async function handleRoute() {
    stopMockTimer();
    closeMobileDrawer();
    const route = parseHash();
    state.currentRoute = route;
    renderSidebar();

    if (route.view === "subject" && route.slug) {
      await renderSubjectView(route.slug, route.query);
      if (!route.query.q) window.scrollTo({ top: 0, behavior: "instant" });
    } else {
      renderHome();
      window.scrollTo({ top: 0, behavior: "instant" });
    }
  }

  async function init() {
    cacheElements();

    // Mobile drawer events
    els.mobileMenuBtn.addEventListener("click", openMobileDrawer);
    els.sidebarCloseBtn.addEventListener("click", closeMobileDrawer);
    els.sidebarBackdrop.addEventListener("click", closeMobileDrawer);

    // Close AI provider popover menus when clicking outside or pressing Escape
    document.addEventListener("click", (evt) => {
      if (!evt.target.closest(".ai-split-wrap")) {
        closeAllAiMenus();
      }
    });
    document.addEventListener("keydown", (evt) => {
      if (evt.key === "Escape") closeAllAiMenus();
    });

    // Theme toggles (mobile + desktop)
    document.querySelectorAll(".theme-toggle-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const cur = document.documentElement.getAttribute("data-theme");
        const next = global.StudyStorage.setTheme(cur === "dark" ? "light" : "dark");
        showToast(next === "dark" ? "Dark Mode enabled" : "Light Mode enabled");
      });
    });

    // Progress Export / Import Backup
    els.exportBtn.addEventListener("click", () => {
      const json = global.StudyStorage.exportBackup();
      const blob = new Blob([json], { type: "application/json" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `pyq-study-progress-${new Date().toISOString().slice(0, 10)}.json`;
      a.click();
      URL.revokeObjectURL(url);
      showToast("Study progress backup downloaded!");
    });

    els.importInput.addEventListener("change", async (evt) => {
      const file = evt.target.files && evt.target.files[0];
      if (!file) return;
      try {
        const text = await file.text();
        global.StudyStorage.importBackup(text);
        showToast("Study progress restored!");
        await handleRoute();
      } catch (err) {
        showToast("Invalid backup JSON file.");
      } finally {
        els.importInput.value = "";
      }
    });

    try {
      await loadIndex();
      window.addEventListener("hashchange", handleRoute);
      await handleRoute();
    } catch (err) {
      console.error("Failed to initialize PYQ Studio:", err);
      els.main.innerHTML = `
        <div class="container">
          <div class="empty-filter-state">
            <h2>Unable to Load Study Data</h2>
            <p>Make sure you are serving this folder over HTTP (e.g., <code>python -m http.server</code> or GitHub Pages) so <code>./data/index.json</code> can load.</p>
          </div>
        </div>
      `;
    }
  }

  document.addEventListener("DOMContentLoaded", init);
})(window);
