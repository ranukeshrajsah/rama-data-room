---
id: web-009
title: "Browser Architecture: From HTML to Pixels — The Rendering Pipeline"
domain: internet_and_web
subdomain: browser_architecture
abstract: "How browsers work: the multi-process architecture (browser, renderer, GPU processes), the rendering pipeline (HTML parsing → DOM, CSS parsing → CSSOM, render tree, layout, paint, composite), JavaScript execution and the event loop, and modern browser features."
keywords: [browser architecture, rendering pipeline, DOM, CSSOM, layout, paint, composite, V8, event loop, multi-process]
agent: agent_networks_web
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Chromium documentation", "MDN browser internals", "V8 blog", "WebKit blog", "Firefox source documentation"]
evidence_class: officially_specified
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/20_INTERNET_AND_WEB/09_browser_architecture.md
document_type: document
last_reviewed: 2026-11-25
---

# Browser Architecture

## 1. The browser's job

A browser takes HTML, CSS, JavaScript, and resources (images, fonts, media) and produces pixels on screen while executing code. Modern browsers are sophisticated operating systems — multi-process, multi-threaded, and deeply optimized for performance and security.

## 2. Multi-process architecture

Modern browsers (Chrome, Firefox, Safari, Edge) use **process isolation**:

- **Browser process**: coordinates everything — UI, network, storage, the "main" process.
- **Renderer processes**: one per tab/site — parse HTML/CSS, execute JavaScript, render content. Isolated for security (a compromised tab can't access other tabs or the browser process).
- **GPU process**: handles graphics acceleration — compositing, WebGL, video decode.
- **Utility processes**: network service, audio, storage — sandboxed for security.

This architecture provides **site isolation**: different origins get different processes, preventing Spectre-class attacks and limiting blast radius of exploits. Chrome pioneered this; Firefox and Safari adopted similar models.

## 3. The rendering pipeline

When a browser loads a page, it follows this pipeline:

### 3.1 Parsing

- **HTML parsing**: HTML → **DOM (Document Object Model)** — a tree of nodes representing elements, text, attributes. The parser handles malformed HTML forgivingly (HTML5 spec defines error recovery).
- **CSS parsing**: CSS → **CSSOM (CSS Object Model)** — a tree of style rules.
- **JavaScript parsing**: JS source → AST → bytecode → optimized machine code (in the JS engine).

### 3.2 Render tree construction

DOM + CSSOM → **render tree**: only visible elements (display:none excluded) with computed styles. Each render tree node knows its position, size, and style.

### 3.3 Layout (reflow)

The render tree is laid out — each element gets its position and size. This is where the box model, flexbox, grid, and text wrapping are resolved. Layout is expensive — triggered by DOM changes, style changes, or viewport resize.

### 3.4 Paint

The render tree is painted — filled rectangles, text, images are drawn to layers (bitmaps). Paint happens in raster order; complex paint operations (shadows, gradients) are expensive.

### 3.5 Composite

Layers are composited — the GPU combines layers (for animations, transforms, opacity) into the final image. Compositing is fast; it's why `transform` and `opacity` animations are smoother than layout-triggering properties.

### 3.6 Display

The composited frame is sent to the screen via the display pipeline — typically at 60 Hz (16.67 ms per frame) or 120 Hz on high-refresh displays.

## 4. JavaScript execution

JavaScript runs in the renderer process's JS engine (V8 in Chrome, SpiderMonkey in Firefox, JavaScriptCore in Safari):

- **Parsing**: JS source → AST → bytecode.
- **Execution**: bytecode interpreter → optimizing JIT compiler (TurboFan in V8) → machine code.
- **Event loop**: single-threaded execution with async callbacks — `setTimeout`, `Promise.then`, `fetch().then` schedule work via the event loop.
- **Web APIs**: DOM manipulation, timers, network, storage — the browser's host APIs that JavaScript calls.

JavaScript execution can block rendering — long-running scripts delay paint. Web Workers provide background threads for CPU-intensive work.

## 5. Critical rendering path

The **critical rendering path** is the sequence from HTML to first paint:

1. HTML → DOM
2. CSS → CSSOM
3. DOM + CSSOM → render tree
4. Layout → paint → composite → display

Optimizations target this path:

- **Critical CSS**: inline above-the-fold styles.
- **Async/defer scripts**: don't block parsing.
- **Preload/prefetch**: fetch resources early.
- **Minification**: reduce file sizes.
- **Compression**: gzip/brotli reduce transfer size.

## 6. Modern browser features

- **Service Workers**: intercept network requests — enable offline, push notifications, background sync (PWA foundation).
- **WebAssembly**: run compiled code (C, Rust, etc.) at near-native speed — see dedicated treatise.
- **WebGL/WebGPU**: GPU-accelerated graphics — 3D rendering, ML inference.
- **WebRTC**: real-time communication — video calls, P2P data.
- **WebTransport**: QUIC-based transport for web apps.
- **View Transitions API**: animate between page states.
- **Container queries**: CSS responsive to container size.

## 7. Browser security model

- **Same-origin policy**: scripts from one origin can't access another origin's DOM/data — prevents cross-site scripting.
- **CORS**: controlled cross-origin access via HTTP headers.
- **Sandboxing**: renderer processes are sandboxed — limited OS access.
- **Site isolation**: different origins in different processes.
- **Content Security Policy (CSP)**: restrict script sources.
- **Mixed content blocking**: HTTPS pages can't load HTTP resources.

## 8. Performance characteristics

- **60 fps target**: each frame must complete in 16.67 ms — layout, paint, composite all budgeted.
- **Jank**: dropped frames — caused by long tasks, layout thrashing, excessive repaints.
- **Memory**: browsers manage complex object graphs — leaks cause tab crashes.
- **Network**: HTTP/2 multiplexing, HTTP/3 QUIC, caching, prefetching optimize resource loading.

## 9. The browser as platform

Modern browsers are platforms, not just document viewers: they run applications, games, creative tools, and ML models. The line between "web page" and "application" has blurred — PWAs can be installed, work offline, and access device capabilities. Understanding browser architecture explains both the web's power and its constraints.

## 11. Browser memory management

Browsers manage complex object graphs:

- **Garbage collection**: automatic memory management — but leaks happen.
- **Memory leaks**: detached DOM nodes, closures retaining references, event listeners not removed.
- **Tab crashes**: excessive memory usage → browser kills tab.
- **Heap snapshots**: Chrome DevTools memory panel — analyze object graphs.

Memory management is critical for long-running pages — SPAs that never unload accumulate state.

## 12. The Navigation Lifecycle in Detail

Every page load — a fresh navigation or a history traversal — follows a well-defined pipeline. Understanding it explains where latency hides and which events a developer can hook.

### 12.1 From URL to first byte

When the user types a URL or clicks a link, the browser process (not the renderer) handles the network stack. It resolves DNS, opens or reuses a TCP connection, negotiates TLS if HTTPS is used, and sends the request. The browser process also applies prefetch/prerender hints from `<link rel="prefetch">`, `<link rel="preload">`, and speculation rules, warming connections to likely next destinations.

### 12.2 Response routing and the renderer process

When response headers arrive, the browser process picks (or spawns) a renderer process and forwards the response. Site Isolation policy decides whether a document can share a renderer with its opener: cross-site iframes always get their own process, and even same-site top-level pages may be separated. The document commit point — when the renderer has enough to display — triggers the `DOMContentLoaded` and `load` events on the page.

### 12.3 Navigation timing

The Navigation Timing API exposes the full lifecycle as timestamps: `redirectStart`/`redirectEnd`, `fetchStart`, `domainLookupStart`/`domainLookupEnd`, `connectStart`/`connectEnd`/`secureConnectionStart`, `requestStart`, `responseStart`, `responseEnd`, `domInteractive` (≈ DOMContentLoaded), `domContentLoadedEventEnd`, `domComplete` (≈ load), and `loadEventEnd`. The difference `responseStart − requestStart` is Time to First Byte (TTFB), the single most diagnostic web-performance metric; everything after `domInteractive` is renderer-bound rather than network-bound.

### 12.4 Back/forward cache (bfcache)

Modern browsers implement a back/forward cache: when a user navigates away, the entire page state — DOM, JS heap, scroll position — is frozen in memory so returning via Back or Forward restores it instantly, skipping parsing, scripting, and layout entirely. Pages are ineligible for bfcache when they hold resources that cannot be safely frozen (open IndexedDB transactions, WebSocket connections in some cases, `beforeunload` handlers, certain unload listeners). Chrome DevTools flags bfcache-blocking reasons explicitly. Designing for bfcache eligibility — deferring nonessential work, avoiding unload handlers — is now a first-class performance technique.

## 13. HTML Parsing: The Tree Construction Algorithm

HTML parsing is famously error-tolerant: browsers must render malformed markup because the web's history predates strict validation. The WHATWG HTML specification defines a precise state machine that all conforming parsers implement.

### 13.1 Tokenization and tree construction

The tokenizer consumes bytes, decodes them via the document's character encoding (detected from the BOM, `Content-Type` charset, or `<meta charset>` — sniffed within the first 1024 bytes), and emits tokens: start tags, end tags, character tokens, comments, and DOCTYPE. The tree constructor consumes tokens and maintains a stack of open elements, applying insertion rules per the "in body", "in table", "in head", and other insertion modes.

### 13.2 Foster parenting and formatting reconstruction

Two mechanisms surprise newcomers. First, **foster parenting**: content that appears inside a `<table>` but outside a cell (e.g., stray text) is moved before the table in the DOM, because tables cannot legally contain bare text nodes in that position — the parser relocates it to maintain a valid tree. Second, **adoption agency / formatting element reconstruction**: when markup like `<b><i>text</b>more</i>` crosses element boundaries improperly, the parser clones formatting elements (`<b>`, `<i>`, `<a>`, `<font>`) so the resulting DOM reflects the *intended* formatting rather than the literal tag nesting. This is why `<b><p>bold</b> not bold</p>` renders differently than a strict XML parser would suggest.

### 13.3 Scripting and the parser

A `<script>` without `async` or `defer` executes synchronously at its position: the parser halts, the script downloads (if external) and runs, then parsing resumes. This is why scripts in `<head>` block rendering. `defer` scripts execute after parsing completes but before `DOMContentLoaded`, in document order; `async` scripts execute as soon as they arrive, in arbitrary order. `<script type="module">` is deferred by default. `document.write` during parsing inserts content at the parser's current position — a legacy hazard that forces synchronous parsing and is banned inside async/deferred contexts.

## 14. CSS: Cascade, Specificity, and the CSSOM

CSS is not "styles applied to elements"; it is a cascade of competing declarations resolved by a precisely defined algorithm.

### 14.1 The cascade order

For each property on each element, the browser collects all matching rules and sorts by **origin and importance**: user-agent declarations < user normal < author normal < author `!important` < user `!important` < transition/animation values. Within the same origin, declarations sort by **specificity** (computed as `(a, b, c)` — ID selectors, class/attribute/pseudo-class selectors, type/pseudo-element selectors, compared lexicographically), then by **source order** (later rules win). Modern additions include cascade layers (`@layer`), which let authors declare explicit precedence groups that override specificity — widely adopted for design-system token layering — and `:where()` which contributes zero specificity for exactly this purpose.

### 14.2 CSSOM and computed style

The CSSOM is the object model for stylesheets: `document.styleSheets` exposes `CSSStyleSheet` objects whose `cssRules` can be inspected and mutated at runtime (`element.style` only touches inline style; `getComputedStyle(el)` returns resolved values for every property, including inherited and defaulted ones). Style recalc is lazy: browsers mark elements dirty and recompute only affected subtrees — but a single class change high in the DOM can dirty most of the page, which is why CSS selector efficiency and BEM-style class discipline matter.

### 14.3 Containment and rendering hints

`contain: layout paint size style` tells the browser an element's internals cannot affect the outside, enabling layout/paint isolation. `content-visibility: auto` lets the browser skip rendering off-screen subtrees entirely (used by large feeds). These are the modern tools for bounding style/layout/paint costs in component-heavy pages.

## 15. Layout, Paint, and Composite: A Closer Look

### 15.1 Layout (reflow)

Layout converts the render tree into geometry: every node gets a box with position, size, and relationships. Block layout, inline layout, flexbox, and grid are four distinct algorithms sharing one tree walk. Layout is triggered by changes to geometry-affecting properties (`width`, `margin`, `font-size`, `display`), by viewport resize, and by font loads. It is inherently sequential in the worst case — a width change at the root can force a full-document relayout — and is the most expensive of the three rendering stages on typical content.

### 15.2 Paint

Paint records drawing operations — fill rectangles, draw text, apply filters, clip paths — into display lists per layer. Paint order follows the paint order algorithm: backgrounds/borders of the stacking context root, then negative-z descendants, block-level descendants, floats, inline content, positioned elements with `z-index: auto`/`0`, and finally positive-z descendants. Paint is often the second-most-expensive stage and is the reason `will-change`/`transform` animations exist: they move work from paint to composite.

### 15.3 Compositing

The compositor runs on the GPU (or a dedicated thread) and merges layer textures in z-order at 60/120/144 Hz. Layers are created for elements with 3D transforms, `will-change`, video, canvas, and overlapping positioned elements that the browser heuristically promotes. Each layer has memory cost — a full-viewport layer at devicePixelRatio 3 costs ~8 MB of texture memory — so indiscriminate `will-change: transform` on hundreds of nodes causes jank through memory pressure and texture uploads rather than helping. The DevTools Layers panel and "Paint flashing"/"Layer borders" rendering modes expose this machinery directly.

### 15.4 Rendering pipeline as a pipeline

Frames are produced by a scheduler: input → style/layout → paint → commit → composite → display. JavaScript runs between frames; if a frame's main-thread work exceeds the frame budget (16.7 ms at 60 Hz, 8.3 ms at 120 Hz), frames drop. `requestAnimationFrame` callbacks run just before the next frame's style/layout/paint, making them the correct hook for visual updates; `requestIdleCallback` runs work only when the main thread has spare time.

## 16. The JavaScript Engine Boundary

### 16.1 Parsing and compiling JS

Script text is decoded, parsed into an AST by the engine's parser (V8's Ignition produces bytecode directly; SpiderMonkey uses its own bytecode IR), and compiled lazily: functions are first compiled to bytecode for the interpreter, then hot functions are re-optimized by a JIT tier — V8's Sparkplug (baseline) → Maglev/TurboFan (optimizing); JavaScriptCore's LLInt → Baseline JIT → DFG/FTL; SpiderMonkey's baseline → Warp → IonMonkey. Deoptimization guards let optimized code bail out when assumptions (hidden classes, monomorphic call sites) are violated.

### 16.2 Hidden classes and inline caches

JavaScript objects have no fixed layout at the language level, but engines assign **hidden classes** (maps) describing property layout. Objects created with the same literal shape share a map; adding properties transitions the map. Property access sites use **inline caches** that remember the map seen last time and jump directly to the field offset on hit. Code that mutates object shapes in loops — adding/removing properties, mixing types — thrashes ICs and deoptimizes hot paths; the classic fix is consistent object construction and avoiding polymorphic shapes in hot code.

### 16.3 Garbage collection

V8 uses a generational collector: young objects live in a small "new space" collected frequently by a copying scavenger (objects surviving two scavenges promote to "old space"), while old space uses mark-compact with incremental/concurrent marking to bound pause times. Detached DOM nodes, forgotten timers, and closures capturing large scopes are the usual leak sources; heap snapshots in DevTools reveal retaining paths.

## 17. The Event Loop and Task Sources

The event loop is a single-threaded concurrency model with well-defined queues:

1. **Tasks (macrotasks)**: one task runs per loop iteration — script execution, event dispatch, `setTimeout` callbacks (each `setTimeout` enqueues a new task; nested timeouts are clamped to ~4 ms after five levels).
2. **Microtasks**: after each task and after each callback, the engine drains the microtask queue completely — `Promise` reactions, `queueMicrotask`, `MutationObserver` callbacks, `process.nextTick`-equivalents. Microtasks can starve rendering: an infinite microtask chain blocks paint entirely, which is why `await` points and rendering interleave only at task boundaries.
3. **Rendering steps**: between tasks, the browser may update styles, layout, paint, and composite — but only when needed and when frame budget allows.

Additional task sources include network completion, `postMessage` between agents, `requestAnimationFrame` (rendering-aligned task), and IndexedDB callbacks. Understanding that JavaScript never preempts — a long synchronous loop freezes input, paint, and timers — is the foundation of all frontend performance work: chunk heavy work, yield with `setTimeout`/`scheduler.yield`, and move compute to workers.

## 18. Browser Security Boundaries Inside the Architecture

Process isolation is the security backbone: renderer processes are sandboxed (no direct filesystem/network access — everything proxies through the browser process), the GPU process is sandboxed separately, and the network service often runs as its own sandboxed process so a compromised renderer cannot directly exfiltrate. Site Isolation extends this to per-site renderer processes, containing Spectre-class side channels and DOM-based attacks to a single site. Extension processes run with elevated privileges but are themselves sandboxed per-process-type. These boundaries explain why a renderer exploit is far less damaging than a browser-process compromise — and why the browser process is the most hardened component in the stack.

## 19. Worked Example: Diagnosing a Janky Page

Suppose a dashboard page drops frames when a chart re-renders. A systematic diagnosis walks the pipeline:

1. **Profile the main thread** (DevTools Performance panel): the flame chart shows whether time goes to *Scripting* (JS execution), *Rendering* (style/layout/paint), or *Idle*. If Scripting dominates, the chart library's update path is doing O(n²) data joins; if Rendering dominates, a style change is dirtying a large subtree.
2. **Check forced synchronous layout**: interleaving `offsetHeight` reads with `style` writes inside a loop forces layout per iteration. The fix is batching reads then writes ("layout thrashing" is the classic pathology).
3. **Inspect layers**: if the chart animates via `top`/`left`/`width` instead of `transform`, every frame repaints; switching to `transform: translate()` moves the work to the compositor.
4. **Verify frame budget**: at 120 Hz displays the budget is ~8.3 ms; work that "felt fine" on a 60 Hz monitor may jank on high-refresh hardware.

Each step maps to one stage of the architecture — the pipeline model is not just descriptive, it is the debugging methodology.

## 20. Exercises and Further Reading

**Exercises.** (a) Given the token stream `<table><td>hi</td>stray</table>`, predict the DOM the tree constructor produces, accounting for foster parenting. (b) Explain why `Promise.resolve().then(...)` inside a `requestAnimationFrame` callback runs *after* that frame's paint, while `queueMicrotask` inside the same callback runs *before* it. (c) A page holds a WebSocket open; argue whether it can be bfcache-eligible and what the spec-compliant behavior should be. (d) Compute the specificity of `#nav .item.active`, `.item.active`, and `div.item.active` and predict which rule wins for `<div class="item active">`.

**Further reading.** The WHATWG HTML and CSS specifications define the parsing and cascade algorithms normatively; the HTML Standard's "parsing" section and CSS Cascading 5 are the authoritative references. *High Performance Browser Networking* (Grigorik) covers the network half of navigation. The Chromium and WebKit engineering blogs document implementation details — site isolation, LayoutNG, and the V8 pipeline posts are canonical. For the event loop, "Tasks, microtasks, queues and schedules" by Jake Archibald (jakearchibald.com) remains the definitive explainer.

## 13. Summary

Browsers are sophisticated multi-process systems that parse HTML/CSS/JS, build render trees, lay out and paint content, and execute code — all optimized for performance and security. The rendering pipeline (parse → render tree → layout → paint → composite → display) is the core; the JS engine and event loop handle interactivity; process isolation provides security. Understanding browser architecture explains how the web works and why certain patterns perform well while others jank.
