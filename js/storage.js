/**
 * Client-side persistence via localStorage (learned status, bookmarks, theme, backup).
 * Zero backend required; fully GitHub Pages compatible.
 */
(function (global) {
  const PROGRESS_KEY = "pyq_studio_progress_v1";
  const THEME_KEY = "pyq_studio_theme_v1";

  function loadProgress() {
    try {
      const raw = localStorage.getItem(PROGRESS_KEY);
      if (!raw) return { learned: {}, bookmarked: {} };
      const parsed = JSON.parse(raw);
      return {
        learned: parsed && typeof parsed.learned === "object" ? parsed.learned : {},
        bookmarked: parsed && typeof parsed.bookmarked === "object" ? parsed.bookmarked : {},
      };
    } catch {
      return { learned: {}, bookmarked: {} };
    }
  }

  function saveProgress(state) {
    try {
      localStorage.setItem(PROGRESS_KEY, JSON.stringify(state));
    } catch (err) {
      console.warn("Unable to persist progress to localStorage:", err);
    }
  }

  const state = loadProgress();

  const StorageAPI = {
    isLearned(questionId) {
      return Boolean(state.learned[questionId]);
    },

    isBookmarked(questionId) {
      return Boolean(state.bookmarked[questionId]);
    },

    toggleLearned(questionId) {
      if (state.learned[questionId]) {
        delete state.learned[questionId];
      } else {
        state.learned[questionId] = Date.now();
      }
      saveProgress(state);
      return Boolean(state.learned[questionId]);
    },

    toggleBookmark(questionId) {
      if (state.bookmarked[questionId]) {
        delete state.bookmarked[questionId];
      } else {
        state.bookmarked[questionId] = Date.now();
      }
      saveProgress(state);
      return Boolean(state.bookmarked[questionId]);
    },

    getStatsForIds(questionIds) {
      let learnedCount = 0;
      let bookmarkedCount = 0;
      for (const id of questionIds) {
        if (state.learned[id]) learnedCount++;
        if (state.bookmarked[id]) bookmarkedCount++;
      }
      const total = questionIds.length;
      const pct = total > 0 ? Math.round((learnedCount / total) * 100) : 0;
      return { learnedCount, bookmarkedCount, total, pct };
    },

    exportBackup() {
      return JSON.stringify(
        {
          app: "PYQ Studio",
          exportedAt: new Date().toISOString(),
          progress: state,
        },
        null,
        2
      );
    },

    importBackup(jsonText) {
      const parsed = JSON.parse(jsonText);
      const prog = parsed && parsed.progress ? parsed.progress : parsed;
      if (!prog || typeof prog.learned !== "object" || typeof prog.bookmarked !== "object") {
        throw new Error("Invalid backup format.");
      }
      state.learned = { ...prog.learned };
      state.bookmarked = { ...prog.bookmarked };
      saveProgress(state);
      return state;
    },

    getPreferredTheme() {
      try {
        const saved = localStorage.getItem(THEME_KEY);
        if (saved === "light" || saved === "dark") return saved;
      } catch {
        // Ignore storage errors
      }
      if (global.matchMedia && global.matchMedia("(prefers-color-scheme: dark)").matches) {
        return "dark";
      }
      return "light";
    },

    setTheme(theme) {
      const next = theme === "dark" ? "dark" : "light";
      document.documentElement.setAttribute("data-theme", next);
      const lightLink = document.getElementById("hljs-theme-light");
      const darkLink = document.getElementById("hljs-theme-dark");
      if (lightLink && darkLink) {
        lightLink.disabled = next === "dark";
        darkLink.disabled = next !== "dark";
      }
      try {
        localStorage.setItem(THEME_KEY, next);
      } catch {
        // Ignore storage errors
      }
      return next;
    },
  };

  // Apply saved theme immediately on script execution
  StorageAPI.setTheme(StorageAPI.getPreferredTheme());
  global.StudyStorage = StorageAPI;
})(window);
