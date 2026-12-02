---
id: web-019
title: "Web Performance: Metrics, Optimization, and the User Experience"
domain: internet_and_web
subdomain: performance
abstract: "Web performance engineering: Core Web Vitals (LCP, FID/INP, CLS), the rendering pipeline, resource loading optimization, JavaScript performance, and measurement tools (Lighthouse, WebPageTest, RUM)."
keywords: [web performance, Core Web Vitals, LCP, INP, CLS, optimization, Lighthouse, rendering, bundle size]
agent: agent_networks_web
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["web.dev Core Web Vitals", "Google Chrome performance documentation", "WebPageTest", "Lighthouse documentation", "MDN performance"]
evidence_class: empirically_measured
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/20_INTERNET_AND_WEB/19_web_performance.md
document_type: document
last_reviewed: 2026-11-25
---

# Web Performance

## 1. Why performance matters

Web performance directly affects user experience, business metrics, and search rankings. Google research shows: 53% of mobile users abandon sites taking >3 seconds to load; every 100ms delay reduces conversions by ~1%. Performance is a feature, not an optimization.

## 2. Core Web Vitals

Google's Core Web Vitals measure real user experience:

### 2.1 LCP (Largest Contentful Paint)

**What**: when the largest content element (image, video, text block) renders.
**Target**: < 2.5 seconds.
**Optimizations**: optimize images, preload critical resources, improve server response time, use CDN.

### 2.2 INP (Interaction to Next Paint) — replaced FID

**What**: responsiveness — time from user interaction to visual feedback.
**Target**: < 200 ms.
**Optimizations**: reduce JavaScript execution time, break up long tasks, optimize event handlers, use web workers.

### 2.3 CLS (Cumulative Layout Shift)

**What**: visual stability — unexpected layout shifts during loading.
**Target**: < 0.1.
**Optimizations**: set image dimensions, reserve space for ads/embeds, avoid inserting content above existing content, use `font-display: swap` carefully.

## 3. The rendering pipeline and performance

Recall the pipeline: parse → render tree → layout → paint → composite → display. Each step has performance implications:

- **Parse**: large HTML/CSS/JS slows parsing — minify, compress.
- **Render tree**: complex DOM/CSS slows tree construction.
- **Layout**: expensive — triggered by DOM/style changes; minimize layout thrashing.
- **Paint**: complex styles (shadows, gradients) slow painting.
- **Composite**: cheap — GPU-accelerated; prefer transform/opacity animations.

### 3.1 Layout thrashing

Reading layout properties (offsetWidth, getBoundingClientRect) after writing them forces synchronous layout — expensive:

```javascript
// Bad: layout thrashing
elements.forEach(el => {
  el.style.width = el.offsetWidth + 10 + 'px'; // read then write
});

// Good: batch reads and writes
const widths = elements.map(el => el.offsetWidth); // read all
elements.forEach((el, i) => {
  el.style.width = widths[i] + 10 + 'px'; // write all
});
```

## 4. Resource loading optimization

### 4.1 Critical rendering path

- **Critical CSS**: inline above-the-fold styles.
- **Async/defer scripts**: don't block parsing — `<script async>` or `<script defer>`.
- **Preload/prefetch**: fetch critical resources early.
- **DNS prefetch/preconnect**: resolve domains early.

### 4.2 Images

- **Modern formats**: WebP/AVIF — 25–35% smaller than JPEG/PNG.
- **Responsive images**: `srcset`/`sizes` — serve appropriate size.
- **Lazy loading**: `loading="lazy"` — defer off-screen images.
- **Dimensions**: always set width/height — prevents CLS.

### 4.3 JavaScript

- **Code splitting**: lazy-load routes/features — reduce initial bundle.
- **Tree shaking**: remove unused code.
- **Minification**: remove whitespace/comments.
- **Compression**: gzip/brotli — 60–80% reduction.
- **Module preloading**: `<link rel="modulepreload">`.

### 4.4 Fonts

- **Font-display**: `swap` shows fallback text immediately.
- **Subset fonts**: only needed characters.
- **Preload fonts**: fetch critical fonts early.

## 5. JavaScript performance

- **Long tasks**: tasks > 50ms block the main thread — break them up.
- **Web Workers**: move CPU-intensive work off main thread.
- **requestAnimationFrame**: sync animations to display refresh.
- **Debounce/throttle**: limit expensive operations on scroll/resize/input.
- **Virtual scrolling**: render only visible items for long lists.

## 6. Measurement tools

### 6.1 Lighthouse

Chrome DevTools audit — scores performance, accessibility, best practices, SEO. Run in CI for regression testing.

### 6.2 WebPageTest

Real browser testing from multiple locations/devices — detailed waterfall, filmstrip, video. The gold standard for performance testing.

### 6.3 Real User Monitoring (RUM)

Measure actual user experience — Google Analytics, Sentry, custom telemetry. RUM data is the ground truth — lab tests don't capture real-world conditions.

### 6.4 Chrome DevTools

Performance panel: record and analyze rendering, JavaScript, network. Memory panel: heap snapshots for leak detection.

## 7. Performance budgets

Set explicit limits:

- **Bundle size**: < 200KB compressed for initial JS.
- **Image budget**: < 500KB total above-fold images.
- **Request count**: < 50 requests for initial load.
- **LCP**: < 2.5s, **INP**: < 200ms, **CLS**: < 0.1.

Budgets prevent performance regression — enforce in CI.

## 8. Common performance anti-patterns

- **Render-blocking resources**: synchronous CSS/JS in head.
- **Unoptimized images**: huge PNGs, no responsive sizing.
- **Excessive JavaScript**: large frameworks for simple pages.
- **Layout thrashing**: interleaved reads/writes.
- **No caching**: missing cache headers.
- **Third-party scripts**: analytics, ads, widgets slowing pages.
- **No code splitting**: monolithic bundles.

## 9. The performance mindset

Performance is not a one-time optimization — it's a continuous discipline:

- **Measure**: establish baselines, track metrics over time.
- **Prioritize**: focus on Core Web Vitals and user-impacting issues.
- **Automate**: performance budgets in CI, Lighthouse audits.
- **Iterate**: optimize incrementally — small improvements compound.

## 10. Summary

Web performance is measured by Core Web Vitals (LCP, INP, CLS) and optimized through the rendering pipeline, resource loading, and JavaScript efficiency. The tools are mature (Lighthouse, WebPageTest, RUM); the discipline is measuring relentlessly, prioritizing user-impacting issues, and enforcing budgets. Performance is not optional — it's a competitive advantage and a user right.

## 11. Performance models: RAIL and loading vs runtime

### 11.1 Loading performance vs runtime performance

Two distinct regimes:

- **Loading**: time from navigation start to the page being usable — dominated by network (TTFB, transfer size), parsing, and the critical rendering path.
- **Runtime**: what happens after load — interaction latency, animation smoothness, memory growth, main-thread congestion.

LCP and (formerly) FID live mostly in loading; INP is almost entirely runtime. Optimizing loading does nothing for INP and vice versa — diagnose which regime the symptom belongs to before reaching for fixes.

### 11.2 The RAIL model

Google's RAIL framework gives per-interaction budgets:

- **Response**: acknowledge input within 100ms.
- **Animation**: produce a frame within 16ms (60fps) — 8ms for 120Hz displays.
- **Idle**: use idle time for deferred work.
- **Load**: deliver meaningful content within 1 second (the "under one second" goal; CWV thresholds are the pragmatic targets).

The 100ms/16ms budgets explain why long tasks (>50ms) hurt: a 200ms task blocks the frame budget several times over, and input queued behind it waits the full duration — that wait *is* INP.

## 12. Measuring Core Web Vitals correctly

### 12.1 Lab vs field data

- **Lab data** (Lighthouse, WebPageTest): controlled environment, reproducible, good for debugging. Throttled CPU/network approximates a mid-range device — but it is still *one* device, *one* run.
- **Field data** (RUM, CrUX): real users, real devices, real networks — the ground truth Google ranks on. A page can score 95 in the lab and "Poor" in the field if most users are on slow Androids over 3G.

**CrUX** (Chrome UX Report) aggregates anonymized field data at origin and URL granularity — the same data Search Console surfaces. Check CrUX before optimizing: field percentiles (p75) tell you what typical users experience, not your dev machine's experience.

### 12.2 Percentiles matter

Vitals are evaluated at the **75th percentile**: a site "passes" if ≥75% of page views meet the threshold. This means you can't fix the metric by helping only fast users — the slow tail dominates. Conversely, outliers (bots, misconfigured monitors) pollute field data, which is why p75 rather than p95/average is used.

### 12.3 INP mechanics

INP measures the *worst* interaction latency across the page view (technically the 98th-percentile interaction for pages with many events). Every interaction's latency = input delay + processing time + presentation delay. The dominant term is usually processing time — synchronous JavaScript in the event handler or render work triggered by the state update. Long tasks during the interaction inflate input delay; expensive style/layout/paint inflate presentation delay. Fixing INP almost always means finding the heaviest event handler or render path — not micro-optimizing event listeners.

### 12.4 CLS mechanics

CLS sums *impact fraction × distance fraction* for every unexpected layout shift within the session window. Impact fraction = fraction of the viewport affected; distance fraction = how far elements moved as a fraction of viewport height. An image without dimensions that pushes content down 500px on a 1000px viewport scores ~0.5 — catastrophic. Reserving space with `aspect-ratio` or explicit `width`/`height` attributes makes the shift impossible. `transform` animations don't trigger layout and thus don't cause CLS — another reason compositor-only animations win.

## 13. The rendering pipeline, in performance terms

Recall: HTML → DOM, CSS → CSSOM, merge into render tree → layout → paint → composite → display. Each stage has a cost profile:

- **Parse/compile**: HTML tokenization is fast but large DOMs (100k+ nodes) slow style recalc and layout. CSS is render-blocking; JS is parser-blocking unless `async`/`defer`/`type="module"`.
- **Style recalc**: selector matching scales with DOM size × stylesheet complexity. Deep descendant selectors and universal selectors are expensive; modern engines optimize common cases but pathological stylesheets still hurt.
- **Layout (reflow)**: computes geometry for every element. Triggered by changes to layout-affecting properties (width, height, top, font-size, display). O(viewport-visible complexity) in practice but worst-case large.
- **Paint**: rasterizes to layers/tiles. Expensive for large areas, complex gradients, box-shadows, filters.
- **Composite**: layers are combined on the GPU — cheap and runs off the main thread. `transform` and `opacity` are the only properties guaranteed to stay on the compositor.

### 13.1 The "cheap property" rule

Animating `width`, `top`, `margin`, or `background-position` triggers layout → paint → composite every frame. Animating `transform` and `opacity` skips straight to composite. This single rule explains most animation jank. For layout changes that can't be avoided, `contain: layout paint` or `content-visibility: auto` can scope the damage to a subtree.

### 13.2 Layers and will-change

`will-change: transform` (or `translateZ(0)`) promotes an element to its own compositor layer — pre-paid memory in exchange for smoother animation. Overuse creates thousands of layers and exhausts GPU memory, which can *hurt* performance. Apply it only to elements about to animate, and remove it after.

## 14. Resource loading: the critical path

### 14.1 Waterfall anatomy

Every byte on a page load passes through: DNS lookup → TCP/TLS handshake → TTFB → download → parse/execute. The critical rendering path is the chain of resources that *must* be fetched before first paint: HTML → CSSOM → render. JS is usually not render-blocking with `defer`, but it *is* needed before interactivity — that's the TTI gap LCP/INP partly measure.

### 14.2 Resource hints reference

| Hint | Purpose | When |
|---|---|---|
| `preconnect` | DNS+TCP+TLS early | Third-party origins you'll definitely use |
| `dns-prefetch` | DNS only | Speclative/low-confidence origins |
| `preload` | Fetch critical resource now | LCP image, critical font, hero CSS |
| `prefetch` | Fetch for *next* navigation | Likely next pages (docs → next chapter) |
| `modulepreload` | Fetch ESM module + deps | JS module graphs |
| `prerender`/`speculationrules` | Render whole next page | High-confidence navigations |

Misuse is real: over-preloading wastes bandwidth on devices that didn't need it; `preload` on non-critical resources competes with the LCP resource. Lighthouse flags both unused preloads and missing preloads for the LCP element.

### 14.3 HTTP caching headers

The cheapest performance win is often correct cache headers:

- **Immutable assets** (hashed filenames): `Cache-Control: public, max-age=31536000, immutable` — one year, never revalidate.
- **HTML**: `Cache-Control: no-cache` (must-revalidate) or short `max-age` — always check freshness.
- **API GETs**: `Cache-Control: private, max-age=…` per data volatility; ETags for conditional requests.
- **Service workers** add a second caching layer — coordinate TTLs so they don't fight.

### 14.4 Compression

Brotli (preferred) or gzip on text assets typically cuts 60–80%. Enable at the CDN/server level; ensure `Content-Encoding` is correct and precompressed static assets are served directly (compressing on the fly wastes CPU). Don't compress already-compressed formats (JPEG, WebP, AVIF, WOFF2, video) — you gain nothing and burn CPU.

## 15. Image optimization in depth

Images are usually the largest bytes on the page and the most common LCP element.

- **Format ladder**: AVIF (best compression, ~50% smaller than JPEG at equal quality, slower encode) → WebP (universal support, ~30% smaller) → JPEG/PNG fallback via `<picture>`.
- **Responsive sizing**: `srcset` with width descriptors + `sizes` matching the layout's actual rendered width — serving a 4000px image into a 400px slot wastes ~90% of bytes.
- **The `sizes` attribute is where people err**: it must reflect the *rendered* CSS width including media-query changes, not the file's intrinsic size. Wrong `sizes` makes the browser pick the wrong candidate.
- **Dimensions**: `width`/`height` attributes (or `aspect-ratio` in CSS) reserve layout space — the single most reliable CLS fix.
- **Lazy loading**: `loading="lazy"` defers off-screen images; never lazy-load the LCP image — it *is* the LCP. Use `fetchpriority="high"` on the hero image instead.
- **Blur-up placeholders**: tiny LQIP (low-quality image placeholder) or dominant-color backgrounds improve perceived speed while the full image streams.

## 16. JavaScript runtime performance

### 16.1 The event loop and tasks

JS is single-threaded; the event loop runs one task at a time. A "long task" (>50ms) blocks input processing, rendering, and other tasks. Sources: large synchronous computations, JSON.parse of huge payloads, expensive render work triggered by state updates.

### 16.2 Off-main-thread work

- **Web Workers**: full JS runtime on a separate thread — image processing, parsing, crypto. Transfer ArrayBuffers (zero-copy) rather than cloning.
- **requestIdleCallback**: schedule non-urgent work in idle periods — analytics, prefetching, cache warming.
- **Scheduler.yield() / `scheduler.postTask`**: voluntarily break long tasks to let input/rendering interleave — the modern fix for INP-heavy handlers.

### 16.3 Bundle size discipline

- Audit with source-map-explorer / bundle analyzers; find the "big three" offenders (usually a UI framework + icon set + date library).
- Replace heavy libs with focused ones where feasible (date-fns vs moment/dayjs, lodash-es named imports).
- Defer third-party scripts: analytics, chat widgets, A/B testing are common INP/LCP killers — load them after interaction or on idle.

## 17. Worked example: diagnosing a slow page

Symptom: mobile LCP 4.2s, INP 380ms, CLS 0.25 on a product page.

1. **CrUX/Lighthouse**: LCP element is the hero image (a 2400×1600 JPEG, 480KB, no dimensions, loaded via CSS `background-image`).
2. **Fix LCP**: convert to AVIF/WebP responsive `<img>` with `fetchpriority="high"`, explicit dimensions, preload the chosen candidate. New LCP ~1.8s.
3. **INP trace**: the "add to cart" handler runs a synchronous loop over 50k recommendation items to filter. Move filtering into a Web Worker or paginate the computation with `scheduler.yield()`.
4. **CLS trace**: a promo banner injects above the hero after load, shifting everything 90px. Reserve space with `min-height` or move the banner into the layout flow.
5. **Verify**: re-run Lighthouse (lab sanity) and check CrUX after a week of field data — lab improvement ≠ field improvement if the real bottleneck was third-party scripts on user networks.

## 18. Exercises

1. **RAIL audit**: For a page you use daily, identify one violation per RAIL category and the corresponding fix.
2. **CLS hunt**: Find three elements on a real site that cause layout shift and describe the CSS fix for each.
3. **Hint audit**: Inspect a site's `<head>` — list every resource hint, whether it's justified, and what happens if removed.
4. **INP postmortem**: Using Chrome DevTools Performance panel, record an interaction on a heavy page, identify the long task, and propose a decomposition.
5. **Budget design**: Write a performance budget for a content site (JS/CSS/image/request limits) and describe how you'd enforce it in CI.

## 19. Further reading

- web.dev "Core Web Vitals" and "Performance" learning paths — the canonical references.
- *High Performance Browser Networking* (Ilya Grigorik) — the networking layer underneath all of this.
- *SpeedCurve* / Tammy Everts' articles on real-user measurement and INP.
- Chrome DevTools documentation — Performance panel deep dives.
- HTTP Archive / Web Almanac annual reports for ecosystem-wide performance data.

## 20. Perceived performance and the psychology of speed

Metrics measure time; users experience *perception*. Several techniques improve perceived speed without changing actual load time:

- **Skeleton screens**: render the page structure immediately with placeholder shapes matching final content layout — the brain interprets structure-in-progress as "fast" better than a spinner. Critical: skeletons must match real layout or they cause CLS when content arrives.
- **Progressive rendering**: stream content top-down — text and above-fold images first, below-fold content as it loads. Users perceive early content as faster even when total time is identical.
- **Optimistic UI**: reflect user actions instantly (like, post, add-to-cart) and reconcile with the server response afterward. INP improves because there's no waiting-for-server in the interaction path; failures require rollback UX.
- **Prefetch on intent**: hover/touchstart signals precede clicks by ~100–300ms — use them to prefetch likely navigation targets. Speculation Rules API formalizes this.
- **Instant navigation feel**: even when data loads async, transition immediately to the next view with its loading state — the perception of responsiveness beats actual speed for multi-step flows.

## 21. Third-party scripts: the hidden performance tax

Analytics, tag managers, chat widgets, A/B testing, consent banners, and ad scripts routinely dominate page weight and main-thread time. A single poorly-loaded tag can add hundreds of KB of JS and seconds of INP. Management strategies:

- **Inventory**: list every third-party origin on the page; most teams can't name half of them (tag-manager containers nest other tags invisibly).
- **Load strategy**: defer non-critical tags to `requestIdleCallback`/interaction; never let them block first paint or the LCP.
- **Facade pattern**: replace heavy embeds (YouTube iframe, Twitter widget, chat) with static facades that load the real thing on click — huge wins, no UX loss for users who never interact.
- **Partytown/worker isolation**: run third-party scripts in a web worker so their main-thread cost doesn't affect your page's INP (Partytown by Builder.io popularized this; Cloudflare's Zaraz offers server-side tag execution).
- **Measure their impact**: WebPageTest and Lighthouse attribute main-thread time and bytes per origin — third-party cost is often invisible until measured.

## 22. Edge computing and CDN architecture

Performance increasingly lives at the edge:

- **CDN caching**: static assets served from points of presence near users — cuts RTT and TTFB dramatically. Correct cache-key design (normalize query params, respect `Vary`) determines hit ratio.
- **Edge compute**: Cloudflare Workers, Lambda@Edge, Vercel Edge Functions run logic at PoPs — personalization, A/B routing, geo-targeting, auth checks without a round-trip to the origin.
- **HTML at the edge**: some architectures prerender or cache HTML at the edge for near-static TTFB; dynamic holes get filled client-side or via edge includes.
- **The trade-off**: edge complexity adds failure modes (cache inconsistencies, stale auth) — use it where latency genuinely matters (global audiences, dynamic TTFB), not as a default.

## 23. Continuous performance practice

Mature performance programs share traits:

- **Synthetic monitoring**: scheduled Lighthouse/WebPageTest runs against staging and production catch regressions before users do.
- **RUM alerting**: field-data alerts on p75 vitals per page type — a release that degrades LCP for mobile users fires an alert within hours.
- **Performance reviews**: PR-level checks — bundle-size diffs, new third-party scripts flagged, image additions must include dimensions and modern formats.
- **Game days**: deliberately throttle CPU/network in staging to reproduce field conditions; the lab-vs-field gap is where regressions hide.
