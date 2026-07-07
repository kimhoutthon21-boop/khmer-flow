/* =========================================================================
   KhmerFlow — app.js
   A romanized-Khmer -> Khmer script converter. Pure client-side, no
   frameworks, no network calls required after the initial page load.

   Architecture (kept intentionally decoupled so this same engine can later
   power a mobile keyboard, a browser extension, or an API — see README):

     1. DictionaryStore   -> loads + indexes the dictionary once
     2. Matcher           -> tokenizes text and resolves each token/phrase
                              to Khmer script (exact, then fuzzy)
     3. UI wiring          -> DOM event handlers, counters, toasts, theme
   ========================================================================= */

(function () {
  "use strict";

  /* ======================================================================
     1. DICTIONARY STORE
     ====================================================================== */
  const DictionaryStore = {
    entries: [],
    singleWordMap: new Map(),   // "sousdey" -> {khmer, category, gloss}
    phraseMap: new Map(),       // "som tos" -> {khmer, category, gloss}
    maxPhraseWords: 1,
    ready: false,

    /** Load dictionary.json over HTTP(S); fall back to the embedded
     *  window.__KHMERFLOW_DICTIONARY__ copy when running from file://
     *  (where fetch() of local JSON is blocked by CORS). */
    async load() {
      let data = null;
      try {
        const res = await fetch("dictionary.json", { cache: "no-store" });
        if (res.ok) data = await res.json();
      } catch (err) {
        // Expected when opened as file:// — silently fall through.
      }
      if (!data && window.__KHMERFLOW_DICTIONARY__) {
        data = window.__KHMERFLOW_DICTIONARY__;
      }
      if (!data) throw new Error("No dictionary source available");

      this.entries = data.entries || [];
      this._index();
      this.ready = true;
      return data.meta || { entryCount: this.entries.length };
    },

    _index() {
      for (const entry of this.entries) {
        const { khmer, category, gloss } = entry;
        for (const roman of entry.roman) {
          const key = roman.toLowerCase().trim();
          if (!key) continue;
          const record = { khmer, category, gloss };
          if (key.includes(" ")) {
            if (!this.phraseMap.has(key)) this.phraseMap.set(key, record);
            const wc = key.split(" ").length;
            if (wc > this.maxPhraseWords) this.maxPhraseWords = wc;
          } else {
            if (!this.singleWordMap.has(key)) this.singleWordMap.set(key, record);
          }
        }
      }
    }
  };

  /* ======================================================================
     2. MATCHER — tokenizing, exact matching, fuzzy matching
     ====================================================================== */
  const Matcher = {
    /** Split raw input into alternating word / separator tokens. */
    tokenize(text) {
      const raw = text.match(/[A-Za-z']+|[^A-Za-z']+/g) || [];
      return raw.map((t) => ({
        type: /^[A-Za-z']+$/.test(t) ? "word" : "sep",
        text: t
      }));
    },

    /** Classic Levenshtein edit distance (single-row DP, fast for short words). */
    levenshtein(a, b) {
      if (a === b) return 0;
      const al = a.length, bl = b.length;
      if (al === 0) return bl;
      if (bl === 0) return al;
      let prev = new Array(bl + 1);
      for (let j = 0; j <= bl; j++) prev[j] = j;
      for (let i = 1; i <= al; i++) {
        const cur = [i];
        for (let j = 1; j <= bl; j++) {
          const cost = a[i - 1] === b[j - 1] ? 0 : 1;
          cur[j] = Math.min(
            prev[j] + 1,      // deletion
            cur[j - 1] + 1,   // insertion
            prev[j - 1] + cost // substitution
          );
        }
        prev = cur;
      }
      return prev[bl];
    },

    /** Allowed edit-distance budget scales gently with word length —
     *  short words need to stay strict or nearly every 2-letter word
     *  would collide with something. */
    toleranceFor(len) {
      if (len <= 3) return 0;
      if (len <= 5) return 1;
      return 2;
    },

    /** Find the closest dictionary word within tolerance. Returns
     *  {khmer, category, gloss, distance} or null. */
    fuzzyLookup(word) {
      const tolerance = this.toleranceFor(word.length);
      if (tolerance === 0) return null;

      let best = null;
      let bestDist = Infinity;
      for (const [key, record] of DictionaryStore.singleWordMap) {
        // Cheap pre-filter before running full edit distance.
        if (Math.abs(key.length - word.length) > tolerance) continue;
        const dist = this.levenshtein(word, key);
        if (dist <= tolerance && dist < bestDist) {
          bestDist = dist;
          best = record;
          if (dist === 0) break;
        }
      }
      return best ? { ...best, distance: bestDist } : null;
    },

    /** Convert a full string into an array of rendered segments:
     *  { kind: 'sep' | 'match' | 'fuzzy' | 'unmatched', text } */
    convert(text) {
      const tokens = this.tokenize(text);
      const segments = [];
      let idx = 0;
      let stats = { matched: 0, fuzzy: 0, unmatched: 0 };

      while (idx < tokens.length) {
        const tok = tokens[idx];

        if (tok.type === "sep") {
          segments.push({ kind: "sep", text: tok.text });
          idx++;
          continue;
        }

        // Try longest-phrase-first exact matching (e.g. "som tos" -> សុំទោស)
        let matchedPhrase = null;
        let consumed = 1;

        for (let L = DictionaryStore.maxPhraseWords; L >= 2; L--) {
          const slice = this._collectWords(tokens, idx, L);
          if (!slice) continue;
          const phrase = slice.words.join(" ").toLowerCase();
          if (DictionaryStore.phraseMap.has(phrase)) {
            matchedPhrase = DictionaryStore.phraseMap.get(phrase);
            consumed = slice.tokenSpan;
            break;
          }
        }

        if (matchedPhrase) {
          segments.push({ kind: "match", text: matchedPhrase.khmer });
          stats.matched++;
          idx += consumed;
          continue;
        }

        // Single-word exact match
        const word = tok.text.toLowerCase();
        if (DictionaryStore.singleWordMap.has(word)) {
          segments.push({ kind: "match", text: DictionaryStore.singleWordMap.get(word).khmer });
          stats.matched++;
          idx += 1;
          continue;
        }

        // Fuzzy fallback
        const fuzzy = this.fuzzyLookup(word);
        if (fuzzy) {
          segments.push({ kind: "fuzzy", text: fuzzy.khmer });
          stats.fuzzy++;
          idx += 1;
          continue;
        }

        // Nothing found — keep the original Latin text, dimmed in the UI
        segments.push({ kind: "unmatched", text: tok.text });
        stats.unmatched++;
        idx += 1;
      }

      this._collapseInterWordSpaces(segments);
      return { segments, stats };
    },

    /** Khmer script does not separate words with spaces the way Latin does
     *  (spaces are conventionally used between clauses/sentences instead).
     *  So "sousdey bong" -> "សួស្តី" + " " + "បង" should render as one
     *  unbroken "សួស្តីបង", not "សួស្តី បង". This pass removes a separator
     *  made of *only* plain spaces when it sits directly between two
     *  successfully converted segments. Separators containing punctuation,
     *  newlines, or touching unmatched Latin text are left untouched, since
     *  those breaks are meaningful. */
    _collapseInterWordSpaces(segments) {
      for (let i = 1; i < segments.length - 1; i++) {
        const seg = segments[i];
        if (seg.kind !== "sep") continue;
        if (!/^ +$/.test(seg.text)) continue; // only pure spaces, not \n or punctuation
        const prev = segments[i - 1];
        const next = segments[i + 1];
        const prevIsKhmer = prev && (prev.kind === "match" || prev.kind === "fuzzy");
        const nextIsKhmer = next && (next.kind === "match" || next.kind === "fuzzy");
        if (prevIsKhmer && nextIsKhmer) {
          seg.text = "";
        }
      }
    },

    /** Gather up to L consecutive word-tokens starting at `start`, only
     *  allowing single plain-space separators between them (so phrases
     *  don't span line breaks or punctuation). Returns null if not enough
     *  clean word tokens are available. */
    _collectWords(tokens, start, L) {
      const words = [];
      let i = start;
      let count = 0;
      let lastTokenIndex = start;
      while (count < L && i < tokens.length) {
        if (tokens[i].type !== "word") break;
        words.push(tokens[i].text);
        count++;
        lastTokenIndex = i;
        // peek separator between this word and the next
        if (count < L) {
          const sep = tokens[i + 1];
          if (!sep || sep.type !== "sep" || sep.text !== " ") return null;
          i += 2;
        } else {
          i += 1;
        }
      }
      if (count < L) return null;
      return { words, tokenSpan: lastTokenIndex - start + 1 };
    }
  };

  /* ======================================================================
     3. UI WIRING
     ====================================================================== */
  const el = {
    input: document.getElementById("inputArea"),
    output: document.getElementById("outputArea"),
    emptyState: document.getElementById("emptyState"),
    charCount: document.getElementById("charCount"),
    wordCount: document.getElementById("wordCount"),
    matchInfo: document.getElementById("matchInfo"),
    copyBtn: document.getElementById("copyBtn"),
    clearBtn: document.getElementById("clearBtn"),
    themeToggle: document.getElementById("themeToggle"),
    toast: document.getElementById("toast"),
    dictPill: document.getElementById("dictPill"),
    dictPillDot: document.getElementById("dictPillDot"),
    dictPillText: document.getElementById("dictPillText"),
    flowDivider: document.getElementById("flowDivider"),
    statEntries: document.getElementById("statEntries"),
    statVariants: document.getElementById("statVariants")
  };

  let toastTimer = null;
  function showToast(message) {
    el.toast.textContent = message;
    el.toast.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.toast.classList.remove("show"), 1800);
  }

  function escapeHtml(str) {
    return str
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");
  }

  /** Render the conversion result into the output pane. */
  function renderOutput(result) {
    const { segments, stats } = result;

    if (!segments.length) {
      el.output.innerHTML = "";
      el.output.appendChild(el.emptyState);
      el.matchInfo.textContent = "Waiting for input…";
      return;
    }

    let html = "";
    for (const seg of segments) {
      if (seg.kind === "sep") {
        html += seg.text.replace(/\n/g, "<br>");
      } else if (seg.kind === "match") {
        html += `<span class="matched-word">${escapeHtml(seg.text)}</span>`;
      } else if (seg.kind === "fuzzy") {
        html += `<span class="fuzzy-word" title="Fuzzy match">${escapeHtml(seg.text)}</span>`;
      } else {
        html += `<span class="unmatched-word" title="No dictionary match yet">${escapeHtml(seg.text)}</span>`;
      }
    }
    el.output.innerHTML = html;

    const parts = [];
    if (stats.matched) parts.push(`${stats.matched} converted`);
    if (stats.fuzzy) parts.push(`${stats.fuzzy} fuzzy`);
    if (stats.unmatched) parts.push(`${stats.unmatched} unrecognized`);
    el.matchInfo.textContent = parts.length ? parts.join(" • ") : "Waiting for input…";
  }

  /** Core "live conversion" tick. */
  function runConversion() {
    const text = el.input.value;

    // counters
    const chars = text.length;
    const words = (text.trim().match(/\S+/g) || []).length;
    el.charCount.textContent = `${chars} character${chars === 1 ? "" : "s"}`;
    el.wordCount.textContent = `${words} word${words === 1 ? "" : "s"}`;

    if (!DictionaryStore.ready) return;

    const result = Matcher.convert(text);
    renderOutput(result);

    if (text.trim()) spawnFlowSpark();
  }

  // Light debounce so very fast typing doesn't recompute on every single
  // keystroke tick — imperceptible delay, but keeps things buttery smooth.
  let debounceHandle = null;
  function scheduleConversion() {
    clearTimeout(debounceHandle);
    debounceHandle = setTimeout(runConversion, 60);
  }

  /* --------------------------- flow animation --------------------------- */
  let lastSparkAt = 0;
  function spawnFlowSpark() {
    const now = Date.now();
    if (now - lastSparkAt < 450) return; // throttle
    lastSparkAt = now;

    const isDesktop = window.matchMedia("(min-width:721px)").matches;
    const pathEl = document.getElementById(isDesktop ? "flowPathV" : "flowPathH");
    if (!pathEl) return;
    const d = pathEl.getAttribute("d");

    const spark = document.createElement("div");
    spark.className = "flow-spark";
    spark.style.offsetPath = `path("${d}")`;
    el.flowDivider.appendChild(spark);
    spark.addEventListener("animationend", () => spark.remove());
  }

  /* ------------------------------- copy ---------------------------------- */
  async function copyOutput() {
    const text = el.output.innerText.trim();
    if (!text) {
      showToast("Nothing to copy yet");
      return;
    }
    try {
      await navigator.clipboard.writeText(text);
    } catch (err) {
      // Fallback for browsers without Clipboard API permission
      const range = document.createRange();
      range.selectNodeContents(el.output);
      const sel = window.getSelection();
      sel.removeAllRanges();
      sel.addRange(range);
      document.execCommand("copy");
      sel.removeAllRanges();
    }
    showToast("Copied Khmer text ✓");
    el.copyBtn.classList.add("success");
    setTimeout(() => el.copyBtn.classList.remove("success"), 900);
  }

  /* ------------------------------- clear ---------------------------------- */
  function clearInput() {
    el.input.value = "";
    el.input.focus();
    runConversion();
    showToast("Cleared");
  }

  /* ------------------------------- theme ---------------------------------- */
  function initTheme() {
    const saved = localStorage.getItem("khmerflow-theme");
    const prefersDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
    const theme = saved || (prefersDark ? "dark" : "light");
    document.documentElement.setAttribute("data-theme", theme);
  }

  function toggleTheme() {
    const current = document.documentElement.getAttribute("data-theme");
    const next = current === "dark" ? "light" : "dark";
    document.documentElement.setAttribute("data-theme", next);
    localStorage.setItem("khmerflow-theme", next);
  }

  /* --------------------------- dictionary status --------------------------- */
  function setDictPillLoading() {
    el.dictPillDot.classList.remove("ready");
    el.dictPillText.textContent = "Loading dictionary…";
  }

  function setDictPillReady(meta) {
    el.dictPillDot.classList.add("ready");
    const count = meta.entryCount || DictionaryStore.entries.length;
    el.dictPillText.textContent = `${count} words ready`;
    if (el.statEntries) el.statEntries.textContent = `${count}+`;
    if (el.statVariants && meta.variantCount) {
      el.statVariants.textContent = `${meta.variantCount.toLocaleString()}+`;
    }
  }

  function setDictPillError() {
    el.dictPillDot.classList.remove("ready");
    el.dictPillText.textContent = "Dictionary failed to load";
  }

  /* ------------------------------ keyboard shortcuts ------------------------ */
  function handleShortcuts(e) {
    const ctrl = e.ctrlKey || e.metaKey;
    if (!ctrl) return;

    if (e.key === "Enter") {
      e.preventDefault();
      runConversion();
    } else if (e.key.toLowerCase() === "l") {
      e.preventDefault();
      clearInput();
    } else if (e.key.toLowerCase() === "c") {
      // Only intercept Ctrl+C when the user isn't selecting text inside the
      // input themselves (that should still copy their own selection).
      const selection = window.getSelection().toString();
      if (!selection) {
        e.preventDefault();
        copyOutput();
      }
    }
  }

  /* --------------------------------- init ----------------------------------- */
  function bindEvents() {
    el.input.addEventListener("input", scheduleConversion);
    el.copyBtn.addEventListener("click", copyOutput);
    el.clearBtn.addEventListener("click", clearInput);
    el.themeToggle.addEventListener("click", toggleTheme);
    document.addEventListener("keydown", handleShortcuts);
  }

  async function init() {
    initTheme();
    bindEvents();
    document.getElementById("year").textContent = new Date().getFullYear();
    setDictPillLoading();

    try {
      const meta = await DictionaryStore.load();
      setDictPillReady(meta);
      runConversion();
    } catch (err) {
      console.error("KhmerFlow: failed to load dictionary", err);
      setDictPillError();
    }
  }

  document.addEventListener("DOMContentLoaded", init);
})();
