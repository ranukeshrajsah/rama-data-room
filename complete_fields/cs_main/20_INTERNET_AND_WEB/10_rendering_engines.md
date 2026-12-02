---
id: web-010
title: "Rendering Engines: Blink, WebKit, and Gecko — How Browsers Paint Pixels"
domain: internet_and_web
subdomain: browser_architecture
abstract: "The rendering engines behind browsers: Blink (Chrome/Edge/Opera), WebKit (Safari), Gecko (Firefox) — their architectures, the layout/paint/composite pipeline, JavaScript engines (V8, JavaScriptCore, SpiderMonkey), and how engine differences affect web development."
keywords: [rendering engine, Blink, WebKit, Gecko, V8, JavaScriptCore, SpiderMonkey, layout, paint, composite]
agent: agent_networks_web
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Chromium source code", "WebKit blog", "Mozilla Hacks", "V8 blog", "MDN browser internals"]
evidence_class: officially_specified
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/20_INTERNET_AND_WEB/10_rendering_engines.md
document_type: document
last_reviewed: 2026-11-25
---

# Rendering Engines

## 1. What a rendering engine is

A rendering engine takes HTML, CSS, JavaScript, and resources and produces pixels on screen. Each major browser has its own engine:

- **Blink**: Chrome, Edge, Opera, Brave, Samsung Internet — forked from WebKit in 2013.
- **WebKit**: Safari (and historically Chrome until 2013).
- **Gecko**: Firefox (Mozilla).

These engines differ in architecture, performance characteristics, and feature support — but all implement the same web standards (HTML, CSS, JS).

## 2. Blink: Chromium's engine

Blink is the most widely used rendering engine — powers Chrome (~65% market share) and Chromium-based browsers. Key characteristics:

- **Multi-process**: site isolation, sandboxed renderers.
- **V8 JavaScript engine**: Google's JS engine — fast JIT compilation, used in Node.js.
- **LayoutNG**: modern layout engine (2019+) — handles complex layouts efficiently.
- **Paint/Composite**: GPU-accelerated compositing, Skia graphics library.
- **Blink features**: experimental features behind flags, rapid development cycle.

Blink's dominance means Chrome's behavior often becomes the de facto standard — web developers test in Chrome first.

## 3. WebKit: Safari's engine

WebKit powers Safari on macOS/iOS — the only browser engine on Apple's platforms. Key characteristics:

- **JavaScriptCore**: Apple's JS engine — competitive with V8.
- **Different rendering pipeline**: WebKit's architecture differs from Blink — some CSS features work differently.
- **Privacy focus**: Intelligent Tracking Prevention (ITP), stricter privacy defaults.
- **Mobile optimization**: power efficiency critical for battery life.

Safari's WebKit is the "other" engine developers must test — iOS Safari has unique behaviors (no service worker support until recently, different touch events, etc.).

## 4. Gecko: Firefox's engine

Gecko is Mozilla's rendering engine — powers Firefox. Key characteristics:

- **SpiderMonkey JavaScript engine**: Mozilla's JS engine — pioneered many JS features.
- **Quantum**: Firefox's performance overhaul (2016+) — Servo components, parallel layout/paint.
- **Privacy focus**: Enhanced Tracking Protection, strict fingerprinting resistance.
- **Open source**: Gecko is fully open source — contributions welcome.

Gecko's independence means Firefox often implements standards differently — good for testing interoperability.

## 5. The rendering pipeline (all engines)

Despite architectural differences, all engines follow the same pipeline:

1. **Parse**: HTML → DOM, CSS → CSSOM, JS → bytecode.
2. **Render tree**: DOM + CSSOM → visible elements with styles.
3. **Layout**: position and size calculation — the expensive step.
4. **Paint**: draw to layers (bitmaps).
5. **Composite**: GPU combines layers into final image.
6. **Display**: send to screen at refresh rate.

Engine differences show in *how* each step is implemented — layout algorithms, paint optimization, compositing strategies.

## 6. JavaScript engines

The JS engine is the performance-critical component:

- **V8** (Chrome, Node): Ignition interpreter + TurboFan optimizing compiler — fast startup, excellent peak performance.
- **JavaScriptCore** (Safari): LLInt interpreter + DFG/FTL JIT tiers — optimized for battery life.
- **SpiderMonkey** (Firefox): IonMonkey optimizing compiler + baseline JIT — strong on ARM.

All implement ECMAScript spec but differ in optimization strategies — code that runs fast in one engine may be slow in another.

## 7. Engine differences that matter

- **CSS support**: some features work in Chrome but not Safari (or vice versa) — check Can I Use.
- **Performance**: layout algorithms differ — complex layouts may be faster in one engine.
- **Memory**: garbage collection strategies differ — long-running pages may leak differently.
- **Touch events**: mobile Safari has unique touch behaviors.
- **Privacy features**: each engine implements tracking protection differently.

## 8. Testing across engines

- **BrowserStack/Sauce Labs**: cloud testing on real browsers.
- **Local testing**: Chrome, Firefox, Safari — minimum viable test matrix.
- **WPT (web-platform-tests)**: shared test suite — ensures spec compliance.
- **Progressive enhancement**: build for standards, enhance for specific engines.

## 9. The engine landscape's future

- **Servo**: Mozilla's experimental parallel browser engine — Rust-based, research project.
- **Ladybird**: independent browser engine project — aims to break engine monoculture.
- **WebAssembly**: may reduce engine differences for compute-heavy tasks.
- **Standardization pressure**: WPT and implementer consensus push engines toward convergence.

## 11. Browser engine benchmarks

Engine performance is measured by:

- **Speedometer**: browser-focused benchmark — measures real-world web performance.
- **JetStream**: JavaScript-heavy benchmark.
- **MotionMark**: graphics/rendering benchmark.
- **Octane**: legacy benchmark (deprecated but historically significant).

These benchmarks influence engine development priorities — but real-world performance depends on specific workloads.

## 12. Anatomy of the Three Engines

### 12.1 Blink (Chromium)

Blink descends from WebKit's fork taken by Google in 2013 and is now the dominant engine, powering Chrome, Edge, Opera, Samsung Internet, and most Android browsers. Its layout architecture was rewritten as **LayoutNG** (2019–2021), replacing the legacy "Layout"/"LayoutBlock" hybrid with a clean separation: Layout produces a fragment tree (LayoutObject-free in the hot path), Paint produces paint chunks, and compositing is explicit. Blink is C++ and is deeply integrated with V8, the network stack (Cronet on Android/ChromeOS), and the multi-process "site isolation" sandbox inherited from Chromium.

### 12.2 WebKit (Safari)

WebKit remains the engine of Safari on macOS/iOS and all WebKit-embedded browsers (including iOS's mandatory engine for third-party browsers). Architecturally WebKit splits into **WebCore** (layout, rendering, DOM, CSS — the "engine" proper) and **JavaScriptCore** (JSC), with a separate **WebKit2** UI-process/NetworkProcess/WebContent-process architecture. WebKit is notable for its **accelerated composing model** (GraphicsLayers composited by the UI process) and its historically strong standards positions — many features ship in WebKit first because Apple treats it as the reference for its platforms.

### 12.3 Gecko (Firefox)

Gecko is Mozilla's engine, C++ with an increasing Rust component layer. Its historic architecture used a **frame tree** (layout built frames for each element) — a design Gecko is gradually replacing with a Servo-inspired parallel style and layout pipeline. JavaScript is handled by **SpiderMonkey**, which pioneered many JIT techniques (baseline Warp, IonMonkey optimizing tiers, and the newer WarpBuilder). Gecko's accessibility (a11y) implementation is among the most complete of the three engines, which is why Firefox is often the reference for assistive-technology behavior.

### 12.4 Quick comparison

| Dimension | Blink | WebKit | Gecko |
|---|---|---|---|
| Primary language | C++ | C++ | C++ / Rust |
| JS engine | V8 | JavaScriptCore | SpiderMonkey |
| Layout core | LayoutNG fragment tree | Legacy WebCore layout | Frame tree → Servo-inspired |
| Style engine | Blink style | WebCore style | Servo style system (Rust) |
| Compositing | cc (Chromium compositor) | UI-process compositing | Layers/ WebRender |
| Notable strength | Chrome platform reach | iOS platform | Standards/a11y depth |

## 13. The JavaScript Engines in Depth

All three JS engines implement the same ECMAScript semantics but differ in architecture and optimization strategy.

### 13.1 V8 (Chrome, Node.js, Edge, Deno)

V8's pipeline: Ignition bytecode interpreter → Sparkplug (fast baseline compiler) → Maglev (mid-tier optimizing) → TurboFan (top-tier optimizing compiler). V8 pioneered hidden classes, inline caches, pointer compression, and concurrent marking; its **sandbox** project isolates the V8 heap so a memory-corruption bug cannot reach the rest of the process — a direct response to renderer exploits. V8 also powers Node.js, so its performance profile affects server-side JS as much as browsers.

### 13.2 JavaScriptCore (Safari, Bun historically)

JSC's tiers: LLInt (low-level interpreter) → Baseline JIT → DFG (data-flow-graph optimizing) → FTL (faster-than-light, more aggressive). JSC introduced many innovations (the "FTL" tier, concurrent JIT, the `--useConcurrentJIT` model) and is generally regarded as having very strong peak throughput on Apple silicon, though its benchmark lead varies by workload. JSC is also embedded well beyond browsers — Apple's system frameworks use it for AppleScript-adjacent automation and system extensions.

### 13.3 SpiderMonkey (Firefox)

SpiderMonkey historically used a two-tier model (baseline + IonMonkey) with WarpBuilder (2022) adding a mid-tier and enabling IonMonkey to compile directly from bytecode — simplifying the pipeline and improving memory. SpiderMonkey is notable for shipping first implementations of many TC39 proposals and for its deep integration with Gecko's cycle collector for DOM/JS unified garbage collection.

### 13.4 Interop reality

Because all engines implement the same spec, differences appear in *performance characteristics* and *timing/edge cases*, not semantics — with one caveat: newly standardized features (Temporal, decorators, import attributes) ship in engines at different times, tracked by the compat data in MDN's browser-compat-data repository. "Works in Chrome, fails in Safari" is usually a missing engine feature or a subtle spec-timing difference, not an engine bug per se.

## 14. Style, Layout, and Paint: Engine-Specific Strategies

### 14.1 Style resolution

Blink computes style by walking the DOM and matching selectors against rule sets stored in `RuleSet` hash tables indexed by element id/class/tag. WebKit uses a similar rule-map approach with an added "matched properties cache." Gecko's style system is being replaced by **Servo's style system** — a data-parallel Rust implementation that distributes selector matching across cores and stores computed styles in a compact `ComputedValues` structure shared between Servo and Gecko. This is the most consequential architectural shift in engine history: style resolution, previously single-threaded, becomes parallel.

### 14.2 Layout

Blink's LayoutNG produces a **fragment tree** — an immutable-ish tree of layout fragments that paint and composite consume directly. WebKit retains its older layout model where render objects are both layout and paint participants. Gecko's frame tree is being phased out in favor of Servo-derived layout for many element types. The practical consequence: layout algorithms are converging toward the CSS spec's expectations (flexbox/grid correctness) but still differ in edge cases — known interop bugs are tracked in WPT and fixed in engine-specific ways.

### 14.3 Paint and composite

Blink's `cc` (Chrome Compositor) is a mature, GPU-first compositor with explicit display lists. WebKit's compositing is integrated with the UI process — layers are promoted to the UI process's rendering surface, which historically gives Safari efficient memory use but has caused bugs around layer promotion heuristics. Gecko's **WebRender** (Rust, now default in Firefox) is a GPU-accelerated 2D renderer that builds a retained display list and does minimal per-frame CPU work — a fundamentally different paint architecture from Blink's and WebKit's.

## 15. Interoperability: How Engines Converge

### 15.1 The web-platform-tests (WPT) project

WPT is the shared conformance suite all three engines run in CI. A feature "ships" when implementations pass WPT; interop is measured by the **Interop 2024/2025** reports that track per-feature pass rates across engines. Features like CSS Grid, custom properties, and container queries reached high interop after years of WPT-driven fixes — the data, not intuition, now guides prioritization.

### 15.2 Where engines still diverge

- **Newly standardized APIs**: shipping order and bug-fix depth vary.
- **Performance heuristics**: layer promotion, scheduling priorities, GC pacing.
- **Privacy/security defaults**: fingerprinting resistance, tracking protection differ deliberately.
- **Edge-case spec interpretations**: WPT reduces but does not eliminate divergence.

### 15.3 Engine-specific debugging

Each engine ships its own DevTools: Chrome DevTools (Blink+V8), Web Inspector (WebKit), and Firefox DevTools (Gecko+SpiderMonkey). They expose the same underlying concepts (DOM, CSSOM, layers, JS profiler) but with engine-specific panels — V8's heap snapshots and coverage differ from JSC's and SpiderMonkey's. Cross-browser debugging is therefore a skill in reading *three* sets of tooling for the same underlying web.

## 16. Worked Example: A CSS Feature Rollout

Suppose a team wants to adopt **container queries** (`@container`). The rollout process is a study in engine differences:

1. **Baseline check**: all three engines shipped container queries by 2023, so the feature is safe — but Safari's implementation historically had subtler containment-intrinsic-size edge cases, so WPT-derived tests are run on all three.
2. **Feature detection**: `@supports (container-type: inline-size)` is used rather than user-agent sniffing — the standard, robust approach.
3. **Progressive enhancement**: the layout is designed so the container-query layout is an *enhancement* over a flexbox fallback — the page is correct on old engines and improved on new ones.
4. **Performance validation**: container queries can trigger style recalc when container size changes; on Blink this interacts with layout containment, so the team verifies no layout thrashing on resize in Chrome and Safari specifically.

The engine-diversity reality means *testing on real engines* is non-negotiable — emulators and JSDOM do not replicate layout or GC behavior.

## 17. Deeper Mechanics: How the Engines Actually Work

### 17.1 The parsing front-end

All three engines implement the WHATWG HTML tree-construction state machine but organize it differently. Blink's `HTMLTreeBuilder` and `HTMLTokenizer` are C++ classes; WebKit's `HTMLTreeBuilder`/`HTMLTokenizer` in WebCore are similar in spirit; Gecko's parser moved to a Rust implementation (`html5ever`, the same parser Servo uses) with a C++ glue layer — one of the first places Gecko adopted Rust wholesale. The observable differences are minimal (all conform to the spec), but performance on pathological markup differs: deeply nested tables, enormous attribute counts, and adversarial token streams stress different tokenizer paths.

### 17.2 Memory and garbage collection across engines

- **V8**: generational mark-compact with concurrent markers and a heap sandbox for exploit mitigation; DOM wrappers use Oilpan (Blink's C++ GC) unified with V8's heap.
- **JSC**: a parallel-marking generational collector with a separate "tiny" heap for small objects; strong integration with WebCore's own GC.
- **SpiderMonkey**: a cycle-collecting GC that is *unified* with Gecko's DOM — the same collector handles JS objects and DOM nodes, avoiding the cross-heap reference problem that Blink solves with Oilpan.

The unified-vs-separate heap choice is a real architectural fork: unified collectors simplify cross-language references but must trace DOM graphs; separate heaps are faster for JS but need write barriers for DOM→JS references.

### 17.3 The compositor boundary

Blink's `cc` runs on a dedicated thread and consumes display lists; layer promotion is decided heuristically (will-change hints, animation activity, overlap). WebKit promotes layers to the UI process where possible — this makes Safari's compositing cheaper on iOS but means bugs in layer promotion appear as visual glitches. WebRender replaces paint with a retained-scene model: the display list is built once and mutated minimally, so scrolling and animation are near-free on the CPU — at the cost of a more complex scene-graph abstraction.

### 18. Anti-patterns and engine-specific pitfalls

- **Over-promotion of layers**: adding `will-change: transform` everywhere creates hundreds of compositor layers, exhausting GPU memory — each engine has different heuristics and different failure modes (Chrome drops frames, Safari may flash).
- **Forced synchronous layout**: reading `offsetHeight` between writes forces layout per iteration — all engines suffer, but Blink's LayoutNG makes the cost more predictable.
- **Excessive DOM size**: layout and style scale with DOM node count; engine differences show up most on pages with tens of thousands of nodes.
- **Assuming JIT warmup**: cold JIT code is interpreted; benchmarks must warm up or they measure the interpreter, not the optimized tier — a classic benchmarking pitfall across all engines.

## 19. Exercises and Further Reading

**Exercises.** (a) Explain why a unified GC (SpiderMonkey) and a separated heap + wrapper approach (Blink's Oilpan+V8) each have advantages; give one workload where each wins. (b) A CSS feature ships in Chrome and Firefox but not Safari; describe the WPT-driven process that would typically be used to reach interop. (c) Sketch the V8 tier-up pipeline for a function called in a tight loop, naming the role of Sparkplug, Maglev, and TurboFan and what triggers deoptimization. (d) Why does WebRender's retained-scene model make scrolling cheap compared to repaint-per-frame models? (e) A page uses `will-change: transform` on 500 elements; predict the failure mode in each engine and the fix.

**Further Reading.** *Inside Blink* (Chromium docs) and *WebKit Features in CSS* (WebKit blog) cover engine internals; Mozilla Hacks' "SpiderMonkey" series and the Servo project docs cover Gecko's Rust transition. The web-platform-tests GitHub repo and the Interop project reports are the authoritative sources for cross-engine feature status. V8's blog (v8.dev) and the JavaScriptCore/JSC source documentation are primary references for the JS tiers described above. For a historical view, *The Browser: Anatomy of a Rendering Engine* talks (Google I/O, Chrome Dev Summit) document the LayoutNG rewrite.

## 20. Choosing and Debugging Across Engines

For developers, engine diversity translates into a practical workflow:

- **Test on real browsers**, not just Chromium — Safari's WebKit and Firefox's Gecko have distinct layout and GC behavior that emulators do not reproduce.
- **Use feature detection** (`@supports`, `'x' in window`, try/catch on new APIs) rather than user-agent sniffing; engine differences are about *feature availability*, not identity.
- **Profile per engine**: a bottleneck in Blink (LayoutNG) may be a different bottleneck in WebKit; the flame-graph shape differs even when the symptom is the same.
- **Track WPT/Interop**: before adopting a new web platform feature, check its interop status — features in "Baseline Newly Available" are safe everywhere; "Limited availability" features need fallbacks.

The engine landscape is converging on standards but diverging on performance heuristics — the right mental model is "one web, three optimized implementations," not "one engine with skins."

It is also worth noting what engines *share*: the same HTML parser spec, the same CSS cascade spec, the same ECMAScript semantics, and the same WPT conformance bar. The differentiation is in the parts the spec leaves open — performance heuristics, memory management, privacy defaults, and the speed at which new features ship. That is why the web works at all: enough shared specification to interoperate, enough implementation freedom for each engine to optimize for its platform and users. Understanding both the shared spec and the divergent implementation is the practical skill this chapter develops. For engineers, this means testing on real engines, using feature detection rather than user-agent sniffing, and reading each engine's DevTools as a window into the same underlying web.

## 13. Summary

Rendering engines are the browsers' core — Blink, WebKit, and Gecko each implement the web standards differently, with different performance characteristics and feature support. Understanding engine differences explains why "it works in Chrome but not Safari" happens, why cross-browser testing matters, and how the web's diversity — once a fragmentation problem — has become a resilience feature through standardization.
