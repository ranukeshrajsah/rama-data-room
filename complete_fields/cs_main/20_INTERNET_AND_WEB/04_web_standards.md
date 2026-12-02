---
id: web-004
title: "Web Standards: W3C, WHATWG, and the Standards Ecosystem"
domain: internet_and_web
subdomain: standards
abstract: "How web standards are created and maintained: W3C's formal process, WHATWG's living standards, IETF's transport protocols, browser vendor influence, the standards-vs-implementation dynamic, and why web standards succeed where others fail."
keywords: [web standards, W3C, WHATWG, HTML, CSS, living standard, browser vendors, IETF, ECMA TC39]
agent: agent_networks_web
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources: ["W3C Process Document", "WHATWG HTML Living Standard", "RFC 9110 HTTP Semantics", "ECMA-262 ECMAScript Language Specification", "Berners-Lee, 'Weaving the Web', 1999"]
evidence_class: officially_specified
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/20_INTERNET_AND_WEB/04_web_standards.md
document_type: document
last_reviewed: 2026-11-25
---

# Web Standards

## 1. What makes a web standard

Web standards are specifications that define how browsers should interpret HTML, CSS, JavaScript, and related technologies. Unlike many standards, web standards are **de facto** as much as de jure — what browsers implement *is* the standard, regardless of what documents say. This is because the web's success depends on interoperability, and browser vendors are the ultimate arbiters.

## 2. The standards bodies

### 2.1 W3C (World Wide Web Consortium)

Founded 1994 by Tim Berners-Lee at MIT. Formal, member-driven process with working groups, candidate recommendations, and formal votes. Produces: HTML (historically), CSS specifications, accessibility guidelines (WCAG), semantic web, WebAssembly (with Mozilla/Google/etc.), WebGPU.

W3C's process is thorough but slow — specifications go through Working Draft → Candidate Recommendation → Proposed Recommendation → Recommendation, with implementation evidence required. This rigor produces stable but sometimes outdated specs.

### 2.2 WHATWG (Web Hypertext Application Technology Working Group)

Founded 2004 by Apple, Mozilla, and Opera (later joined by Google, Microsoft) after W3C's XHTML 2.0 effort failed. WHATWG publishes **living standards** — continuously updated documents with no version numbers, reflecting current browser reality. HTML and URL are now WHATWG standards, not W3C's.

The W3C/WHATWG split (2004–2019, when W3C adopted WHATWG's HTML) was a watershed: implementers chose speed and reality over committee process. The result: HTML5's rapid, pragmatic evolution.

### 2.3 IETF (Internet Engineering Task Force)

Transport and protocol standards: HTTP (RFC 9110 series), TLS (RFC 8446), QUIC (RFC 9000), WebSocket (RFC 6455), WebTransport (draft). IETF's RFC process is even more informal than W3C — "rough consensus and running code," documents labeled Standards Track/Informational/Experimental/Beste Current Practice.

### 2.4 ECMA TC39

JavaScript standardization: ECMAScript (ECMA-262) — the language specification. TC39's process is proposal-based: features go through Stage 0–4 (stratified by maturity), with browser implementer consensus required. TypeScript is a Microsoft superset built on ECMAScript — not standardized by TC39 but governed by Microsoft's TypeScript team.

### 2.5 Others

- **WAI**: accessibility standards (WCAG).
- **IANA**: registries for protocols, media types, character sets.
- **Unicode Consortium**: character encoding (UTF-8/UTF-16/UTF-32).
- **Khronos Group**: WebGL, WebGPU, OpenGL ES for the web.

## 3. The standards-vs-implementation dynamic

Web standards exist in a feedback loop with implementations:

1. **Spec first**: a feature is proposed (often by a browser vendor or community).
2. **Implementation**: browsers ship experimental implementations (behind flags).
3. **Interoperability**: browsers converge on compatible behavior.
4. **Standardization**: the converged behavior is written into the spec.

This means **implementations often precede standards** — browser vendors innovate, then standardize what works. The risk: vendor-specific features become de facto standards (e.g., early CSS vendor prefixes `-webkit-`, `-moz-`).

## 4. Why web standards succeed

- **Open process**: anyone can propose; consensus-based; no paywall.
- **Implementer-driven**: browser vendors have incentive to interoperate (web compat is existential).
- **Living documents**: WHATWG's approach reflects reality faster than versioned specs.
- **Backward compatibility**: the web can't break — new features must not break old content. This constraint forces careful evolution.
- **Test suites**: WPT (web-platform-tests) ensures interoperability — a shared test suite browsers must pass.

## 5. The politics of standards

Standards bodies are political arenas:

- **Browser vendor influence**: Google (Chrome), Apple (Safari), Microsoft (Edge), Mozilla (Firefox) dominate — their priorities shape the web.
- **Patent concerns**: standards must be royalty-free (W3C) or RAND — patent-encumbered features are avoided.
- **Competing visions**: app model vs document model, privacy vs functionality, native vs web.
- **Regional/legal pressure**: GDPR drove privacy features; accessibility laws drove WCAG.

## 6. Web platform tests (WPT)

The **web-platform-tests** project (github.com/web-platform-tests/wpt) is the shared test suite for HTML, CSS, JS, and related specs. Browsers run WPT to verify compliance; it's the closest thing to an objective measure of "what is the web." WPT results are public and influence spec development.

## 7. Standards in practice

For web developers:

- **Can I Use** (caniuse.com): browser support matrix for features — essential reference.
- **MDN Web Docs**: the authoritative reference for web APIs and standards — maintained by Mozilla but covering all browsers.
- **Spec reading**: WHATWG HTML, CSS specs, TC39 proposals — dense but authoritative.
- **Polyfills**: implement missing features for older browsers — bridge the gap while standards evolve.

## 8. The future of web standards

Emerging areas: WebAssembly (W3C + community), WebGPU (Khronos + W3C), WebTransport, View Transitions, CSS nesting/container queries, import maps, and the ongoing tension between document and app models. The standards process will continue to evolve — the web's success depends on it staying open and implementer-driven.

## 9. Standards development process in practice

How a feature becomes a web standard:

1. **Problem identification**: a need is identified (by developers, vendors, or community).
2. **Proposal**: a champion writes a spec or polyfill — often a browser vendor.
3. **Implementation**: browsers ship experimental implementations behind flags.
4. **Feedback**: developers test, report issues, propose changes.
5. **Interoperability**: browsers converge on compatible behavior.
6. **Standardization**: the converged behavior is written into the spec.
7. **WPT tests**: shared test suite verifies compliance.

This process is faster than traditional standards bodies — features can ship in months, not years — but also means implementations often precede specifications.

## 10. Summary

Web standards are the contract that makes the web work: W3C's formal rigor, WHATWG's pragmatic living documents, IETF's protocol RFCs, and TC39's proposal process together define what browsers implement. The feedback loop between specifications and implementations — with browser vendors as ultimate arbiters — has produced a uniquely open, evolvable platform. Understanding this ecosystem explains both the web's stability and its capacity for continuous innovation.

## 11. The W3C vs WHATWG split and the living standard model

The Web's standardization has two distinct cultures:

- **W3C (World Wide Web Consortium)**: founded by Berners-Lee (1994) — formal REC track (Working Draft → Candidate Recommendation → Proposed REC → REC), member-driven, historically produced HTML4, CSS2, SVG, accessibility standards (WCAG). Process is rigorous but slow — years from draft to recommendation.
- **WHATWG (Web Hypertext Application Technology Working Group)**: formed 2004 by Apple/Mozilla/Opera after the browser wars froze HTML — produces "living standards" that are continuously updated, never "finished." HTML and DOM are WHATWG specs now; the REC track was abandoned for web platform specs.

The practical result: the web platform evolves weekly, not yearly. Features ship in browsers before they're fully specified; the spec catches up; implementers and spec editors iterate in public (GitHub issues, weekly meetings). This "implement first, standardize what works" model is faster and more pragmatic than traditional standards — but means documentation lags implementation and browser differences persist longer.

## 12. TC39 and the JavaScript standardization process

ECMAScript (JavaScript's formal name) is standardized by ECMA TC39 — a committee of browser vendors and invited experts:

- **Process**: Stage 0 (proposal) → Stage 1 (champion, problem statement) → Stage 2 (draft spec, must have prototype) → Stage 3 (candidate — implementations required in ≥2 browsers) → Stage 4 (finished, ships in next edition). Proposals live on GitHub (tc39/proposals); the spec is spec.html.
- **Yearly editions**: ES2015 (ES6) was the big rewrite (classes, modules, promises, arrow functions); annual editions since then add features incrementally — optional chaining, top-level await, private fields, Array.prototype.at, Temporal (in progress).
- **Design philosophy**: web reality compatibility is paramount — TC39 won't break the web; features must be implementable in all browsers; "ship early, iterate" beats "perfect spec."

TC39's process is the model for web platform evolution: rigorous enough to prevent chaos, flexible enough to ship annually, and transparent enough that every feature's rationale is documented.

## 13. IETF RFCs: the protocol standards track

Where W3C/WHATWG standardize the *web platform*, the IETF standardizes the *protocols beneath it*:

- **RFC process**: Internet-Draft → IESG review → RFC (historic, proposed standard, draft standard, internet standard maturity levels). Rough consensus, running code, "rough consensus and running code" is the guiding principle.
- **Key RFCs**: HTTP/1.1 (RFC 7230-7235 → consolidated RFC 9110-9112 in 2022), HTTP/2 (RFC 7540 → RFC 9113), HTTP/3 (RFC 9114), TLS 1.3 (RFC 8446), QUIC (RFC 9000), WebSocket (RFC 6455), DNS (RFC 1034/1035 → RFC 1035 updates), URI (RFC 3986).
- **Open participation**: anyone can write an Internet-Draft; working groups are open; the "humble pie" principle — you must implement what you propose.

The RFC process's longevity (1969–present, 10,000+ RFCs) and openness made it the model for open protocol standardization — the reason TCP/IP, HTTP, and the web's protocols are royalty-free and universally implementable.

## 14. The W3C Recommendation track in detail

The W3C Process Document defines a formal maturity pipeline that most web specs have now abandoned in favor of WHATWG's living model, but which still governs some domains (e.g., WCAG, certain W3C-only specs). The stages:

1. **Working Draft (WD)**: initial publication; open for comment; may change radically.
2. **Candidate Recommendation (CR)**: the spec is feature-complete; the focus shifts to implementation evidence — at least two independent implementations must interoperate.
3. **Proposed Recommendation (PR)**: final review by W3C members; Advisory Committee votes.
4. **Recommendation (REC)**: the finished standard.

A spec can also move to **W3C Note** (informative, not normative) or be abandoned. The process's strength — implementation evidence before standardization — is also its weakness: specs take years, and by the time they are REC they may describe a web that no longer exists. This is precisely why WHATWG's model won for HTML/CSS-adjacent specs: the living standard never "finishes," it just keeps updating.

## 15. WHATWG living standards: mechanics

The living standard model works because of three design choices:

- **No versions**: the spec is a single continuously-updated document. "HTML5" and "HTML" are the same thing — there is no "HTML6" to wait for. Features are added when implementers agree, not when a committee votes.
- **Implementer-driven editing**: browser engineers (from Apple, Google, Mozilla, Microsoft) are the primary editors. Spec changes require implementer consensus — if no browser will ship it, it doesn't enter the spec.
- **Bidirectional flow**: features can enter the spec *before* shipping (documenting intent) or *after* shipping (documenting reality). The spec tracks implementation, not the reverse.

The practical consequence for developers: there is no "target HTML version" to check. Instead, you check **browser support** (Can I Use, MDN browser-compat-data) for each feature. The spec is the authoritative description of what browsers *should* do; WPT is the authoritative test of what they *do*.

## 16. Comparing the standards bodies

| Body | Domain | Process | Output | Speed | Examples |
|------|--------|---------|--------|-------|----------|
| W3C | Web platform (historical), accessibility, some graphics | Formal REC track | Versioned Recommendations | Slow (years) | WCAG, SVG 1.1, MathML |
| WHATWG | HTML, DOM, URL, Fetch, Streams | Living standard, implementer consensus | Continuously updated specs | Fast (weekly) | HTML, DOM, URL, Infra |
| IETF | Protocols beneath the web | RFC, rough consensus + running code | RFCs (standards track, BCP, informational) | Medium | HTTP, TLS, QUIC, DNS |
| ECMA TC39 | JavaScript language | Proposal stages 0–4 | Annual ECMAScript editions | Annual | ES2024, proposals repo |
| Khronos | GPU APIs on the web | Member consensus | Specifications + conformance tests | Medium | WebGL, WebGPU |
| Unicode Consortium | Character encoding | Technical committee | Unicode Standard, UTS | Annual versions | UTF-8, IDNA |

The pattern: **the closer a standard is to the network protocol layer, the more formal and slow the process** (IETF RFCs are famously conservative); **the closer to the application layer, the more experimental and fast** (TC39 ships yearly, WHATWG ships weekly).

## 17. Why the model works (and when it doesn't)

The web standards model succeeds because of a specific alignment of incentives:

- **Interoperability is existential for browsers**: a browser that can't render the web loses users. This forces vendors to implement each other's features — the strongest possible incentive for standardization.
- **No royalties**: W3C requires royalty-free patents; IETF requires RAND at most. This keeps the platform open.
- **Backward compatibility constraint**: breaking the web is impossible — new features must not break old content. This forces careful, additive evolution.
- **Public process**: meetings are open, specs are on GitHub, decisions are documented. Anyone can participate.

The failure modes are equally instructive: vendor capture (a browser vendor's priorities dominate), patent thickets (rare but chilling), governance gaps (who decides when implementers disagree?), and the "spec lag" problem (documentation trails implementation). The web's standards are not perfect — they are merely the best working system humanity has produced for a problem of this scale.

## 18. Exercises

1. **Process comparison.** A new CSS feature is proposed. Walk it through the likely path to standardization under the current ecosystem: who proposes it, who implements it, what WPT tests are written, and how it appears in the spec. Contrast this with how a new IETF protocol would be standardized.

2. **Living standard analysis.** Pick a feature that shipped in browsers before being fully specified (e.g., early Flexbox, `:has()`, Container Queries). Research its history: when was it implemented, when did the spec catch up, and what problems arose from the gap?

3. **Standards politics.** Investigate one of these controversies: the EME/DRM debate, the `navigator.sendBeacon` privacy debates, or the Privacy Sandbox proposals. Who were the stakeholders, what did each standards body do, and what was the outcome?

4. **WPT investigation.** Find a WPT test for a feature you use (e.g., CSS Grid `subgrid`, JS `Array.prototype.at`). Read the test, identify which browsers pass/fail, and relate the result to the spec's maturity.

5. **Design exercise.** Propose a new web platform feature (e.g., a privacy-preserving API, a new media capability). Describe the champions, the likely objections, the WPT tests needed, and which standards body would own it.

## 19. Further reading

- WHATWG HTML Living Standard — the primary spec.
- W3C Process Document — the formal standardization pipeline.
- RFC 6410, "Reclassifying Simplified BSD License" — example of IETF's process culture.
- TC39 proposals repository (github.com/tc39/proposals) — the JavaScript roadmap.
- "HTML5: The Missing Manual" by Robbins — practical companion to the spec.
- Hégaret et al., "The Standards Ecosystem of the Web" — academic overview.
- W3C Web Platform Tests (github.com/web-platform-tests/wpt) — the implementation contract.

## 20. Standards in practice: the developer's guide

Understanding the standards ecosystem translates to practical developer skills:

**Reading specs**: WHATWG specs are written for implementers, not users — dense, precise, and occasionally ambiguous. MDN is the practical translation; the spec is the authority when MDN and behavior disagree. Key sections to know: HTML's parsing algorithm, CSS's cascade rules, ECMAScript's execution model.

**Checking support**: Can I Use (caniuse.com) provides the browser support matrix — the de facto standard reference. MDN's browser-compat-data (BCD) is the underlying data. Baseline (web.dev/baseline) indicates features supported across all major browsers for 30 months — the modern "safe to use" threshold.

**Proposing features**: the process is open — write a polyfill, prototype in a browser, file an issue on the relevant GitHub repo (whatwg/html, tc39/proposals, w3c/csswg-drafts), champion it through implementer consensus. Most successful features started as one vendor's experiment or a community polyfill.

**Contributing to specs**: WHATWG and TC39 accept pull requests; W3C has member-only working groups but public issue trackers. The barrier is not permission but consensus — you must convince implementers your feature is worth shipping.

## 21. The economics of standards

Web standards have economic dimensions worth understanding:

- **Royalty-free requirement**: W3C and IETF require royalty-free or RAND licensing — this keeps the platform open but excludes some patented technologies (e.g., certain video codecs historically).
- **Implementation cost**: every feature a browser implements is maintenance burden — vendors are conservative about shipping features with unclear demand.
- **First-mover advantage**: a browser that ships a feature first may set the de facto behavior — the spec then codifies it. This creates pressure to implement early even without full consensus.
- **Platform risk**: a feature in one browser but not others is a fragmentation risk — developers avoid it until Baseline support is reached.

The result is a market-like equilibrium: features that solve real problems and have implementer champions ship; features that are politically contentious or technically risky stall. This is not perfect, but it has produced the most interoperable platform in computing history.

## 22. Exercises (continued)

6. **Baseline check.** Pick five CSS/JS features you use regularly (e.g., `:has()`, `Array.prototype.at`, container queries, top-level await, `structuredClone`). Check their Baseline status and browser support. Which would you avoid in a production app today?

7. **Spec archaeology.** Choose a feature with a controversial history (e.g., `document.all`, `navigator.sendBeacon`, Shadow DOM, Web Components). Trace its path: proposal → implementation → standardization → current status. What does the history reveal about the process?

8. **Interop experiment.** Write a small HTML/CSS/JS snippet using a feature with known browser differences (e.g., `:focus-visible`, `aspect-ratio`, `color-mix()`). Test it in multiple browsers and document the differences. Relate them to the spec and implementation status.

9. **Standards essay.** Argue whether web standards should be more formal (W3C-style) or more experimental (WHATWG-style). Use specific examples of features that succeeded or failed under each model.

## 23. Standards governance and accountability

The web standards ecosystem has an accountability problem worth examining: who is responsible when a standard fails? The answer is distributed:

- **Implementers** are accountable to users — a browser that breaks the web loses market share.
- **Spec editors** are accountable to the community — controversial changes face public scrutiny on GitHub issues and mailing lists.
- **Standards bodies** provide legitimacy but limited enforcement — W3C can't force a browser to implement anything.
- **The market** is the ultimate arbiter — features that don't get implemented die; features that get implemented become de facto standards regardless of spec status.

This distributed accountability has produced both resilience (no single point of failure) and gaps (no one is responsible for the web as a whole). The web's governance is a commons — governed by norms, market forces, and public pressure rather than law or hierarchy.
