# KhmerFlow

**Type the way you speak. Read the way it's written.**

KhmerFlow converts Romanized Khmer — the way most Cambodians actually type on
a Latin keyboard — into proper Khmer script, instantly, as you type.

```
Input:  khnhom ot deng te
Output: ខ្ញុំអត់ដឹងទេ
```

KhmerFlow is **not** a translator. It never tells you what a word means — it
only rewrites *how it's written*. `khnhom` always becomes `ខ្ញុំ`, never
"I" or "me".

---

## Why this exists

Typing Khmer script requires a Khmer keyboard layout most people don't have
installed, don't know the layout for, or find slow compared to the Latin
keyboard they already use every day. So most Cambodians type Khmer using
Latin letters ("Romanized Khmer") in chats and captions instead of writing
in Khmer script at all. KhmerFlow removes that friction: keep typing on your
normal keyboard, and get correct Khmer script back in real time.

---

## Features

- **Live conversion** — every keystroke is converted, no button required
- **Multi-spelling support** — `khnhom`, `knhom`, `khnom`, `knum`, `knyom` all resolve to `ខ្ញុំ`
- **Fuzzy matching** — small typos (`sousdy` instead of `sousdey`) still convert correctly
- **Phrase-aware** — recognizes multi-word expressions (`som tos` → `សុំទោស`) before falling back to word-by-word
- **100% offline** — the dictionary lives in the browser; no server, no API key, no network dependency
- **Copy / Clear / live counters** — one-click copy of the Khmer output, one-click clear, live character & word counts
- **Dark mode** — persisted across visits
- **Keyboard shortcuts** — `Ctrl+Enter` convert now, `Ctrl+C` copy, `Ctrl+L` clear
- **Responsive** — works from a phone screen up to a wide desktop monitor

---

## Folder structure

```
KhmerFlow/
├── index.html          # Page structure: hero, converter UI, features, footer
├── style.css            # All styling: design tokens, glassmorphism, animation, responsive rules
├── app.js                # Dictionary loading, tokenizer, fuzzy matcher, UI wiring
├── dictionary.json        # Canonical word/phrase data (source of truth)
├── dictionary.js           # Auto-generated offline copy of dictionary.json, loaded via <script>
├── build_dictionary.py      # Script that generates dictionary.json + dictionary.js from source entries
├── favicon.svg               # App icon / logo mark
└── README.md
```

## How to run

KhmerFlow has no build step and no dependencies. Two ways to run it:

**Option A — just open it**
Double-click `index.html`, or drag it into your browser. It works immediately.
(Under the hood, the browser can't `fetch()` a local JSON file when opened this
way, so `app.js` automatically falls back to the copy embedded in
`dictionary.js` — see "How the dictionary works" below.)

**Option B — serve it locally** (recommended for development)
```bash
cd KhmerFlow
python3 -m http.server 8080
# then open http://localhost:8080
```
When served over `http://` or `https://`, `app.js` fetches `dictionary.json`
directly.

No installation, no npm, no build tools required either way.

---

## How the dictionary works

`dictionary.json` is a flat list of entries:

```json
{
  "khmer": "សួស្តី",
  "roman": ["sousdey", "suosdey", "soursdey", "sousday"],
  "category": "greetings",
  "gloss": "hello"
}
```

- `khmer` — the correct script output
- `roman` — every accepted spelling that should map to it
- `category` — used for dictionary stats in the UI (not shown to the end user as a grouping yet — reserved for a future browsing/search feature)
- `gloss` — a short internal reference note. KhmerFlow never displays this as a translation; it exists purely so the dictionary is self-documenting and to support a possible future "hover to preview" affordance.

At startup, `app.js` builds two in-memory indexes from this list:

- **`singleWordMap`** — every single-word spelling → Khmer script, for O(1) exact lookup
- **`phraseMap`** — every multi-word spelling (like `"som tos"`) → Khmer script, so common expressions convert as a whole rather than word-by-word

`dictionary.js` is an auto-generated, byte-for-byte equivalent of
`dictionary.json`, wrapped as `window.__KHMERFLOW_DICTIONARY__ = {...}` so it
can be loaded with a plain `<script>` tag. This is what makes KhmerFlow work
the instant you open `index.html` directly, with no local server and no
internet connection. Both files are produced from the same source list by
`build_dictionary.py` — regenerate both together after editing entries:

```bash
python3 build_dictionary.py
```

`build_dictionary.py` also **auto-expands spelling variants**. Because
Romanized Khmer has no single agreed spelling system, the same word shows up
with many different transliterations in the wild. Rather than hand-typing
every possibility, the script takes each hand-written spelling and applies
common substitution patterns real typists use (`kh↔k`, `ph↔p`, `ou↔u`,
`ei↔ey`, collapsing doubled letters, and others), then dedupes the result.
This is what takes the dictionary from a few hundred hand-written spellings
to well over a thousand recognized variants.

---

## How fuzzy matching works

Exact dictionary lookups happen first — they're instant and unambiguous. If
a typed word doesn't match any known spelling exactly, KhmerFlow falls back
to **edit-distance matching** (Levenshtein distance) against every
single-word entry in the dictionary:

1. Compute an edit-distance "budget" from the word's length:
   - 1–3 letters → 0 (exact only — short words are too easy to collide with something else)
   - 4–5 letters → 1 edit allowed
   - 6+ letters → 2 edits allowed
2. Compare the typed word against every dictionary word within that budget (a
   quick length-difference pre-filter keeps this fast).
3. Return the closest match, if any is within budget.

Matched output is visually distinguished in the UI: exact matches get a solid
underline, fuzzy matches get a dashed underline, and anything unrecognized is
shown dimmed in its original Latin form rather than guessed at incorrectly.

Multi-word phrases are matched **before** fuzzy logic runs, longest phrase
first, so `"som tos"` resolves as one unit (`សុំទោស`) instead of two separately
fuzzy-matched words.

---

## Code quality notes

- No frameworks, no build tools, no external runtime dependencies — pure HTML/CSS/JS
- `app.js` is split into three clearly separated concerns: `DictionaryStore` (loading/indexing), `Matcher` (tokenizing + matching), and UI wiring — so the matching engine can be lifted out and reused with no changes
- Input is debounced (60ms) so fast typing never causes visible lag
- All dictionary lookups are simple `Map` lookups (O(1)) except the fuzzy fallback, which only runs when an exact match fails

---

## Future roadmap

KhmerFlow's engine (`DictionaryStore` + `Matcher` in `app.js`) is deliberately
decoupled from the DOM so it can be reused as-is:

- **Android keyboard (IME)** — wrap the matcher in an Android InputMethodService; reuse `dictionary.json` unchanged
- **iOS keyboard extension** — same matcher, ported to Swift, or run via a JS bridge
- **Chrome extension** — inject the matcher into text fields across the web for live-as-you-type conversion anywhere, not just this site
- **Electron desktop app** — wrap this exact web app for a native-feeling desktop experience
- **Public API** — expose `Matcher.convert()` behind a small HTTP service for third-party developers
- **Community-contributed dictionary** — accept spelling submissions to keep expanding coverage of slang and regional variants
- **Contextual disambiguation** — use surrounding words to pick between multiple Khmer words that share a romanization
- **Khmer → Romanized (reverse mode)** — help people unfamiliar with Khmer script sound words out

---

## Tech stack

HTML5, CSS3, vanilla JavaScript (ES2017+). No frameworks, no bundler, no
package.json. Runs entirely client-side.
#   k h m e r - f l o w 1  
 