---
id: web-017
title: "Frontend Architecture: SPAs, MPA, and Modern Web Application Patterns"
domain: internet_and_web
subdomain: web_architecture
abstract: "Frontend architecture patterns: Multi-Page Applications vs Single-Page Applications, component-based design, state management, routing, performance optimization, and modern frameworks (React, Vue, Angular, Svelte)."
keywords: [SPA, MPA, React, Vue, Angular, Svelte, component, state management, routing, frontend architecture]
agent: agent_networks_web
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["React documentation", "Vue documentation", "Angular documentation", "Svelte documentation", "web.dev"]
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/20_INTERNET_AND_WEB/17_frontend_architecture.md
document_type: document
last_reviewed: 2026-11-25
---

# Frontend Architecture

## 1. The frontend's role

The frontend is what users see and interact with — the client-side of web applications. Modern frontends are sophisticated applications: routing, state management, API calls, real-time updates, offline support, and complex UI.

## 2. MPA vs SPA

### 2.1 Multi-Page Applications (MPA)

Traditional web apps: each page is a separate HTML document; navigation causes full page reload.

- **Pros**: simple, SEO-friendly, no JavaScript framework needed, works without JS.
- **Cons**: slow navigation (full reload), state lost between pages, more server load.
- **Examples**: WordPress, traditional server-rendered apps, Rails/Django apps.

### 2.2 Single-Page Applications (SPA)

JavaScript apps: load once, then update dynamically without page reloads.

- **Pros**: fast navigation (no reload), rich interactivity, app-like experience.
- **Cons**: SEO challenges (need SSR/SSG), larger initial bundle, requires JavaScript.
- **Examples**: Gmail, Twitter, Facebook, most modern web apps.

### 2.3 The middle ground

- **SSR (Server-Side Rendering)**: server renders HTML, client hydrates — SEO-friendly SPAs.
- **SSG (Static Site Generation)**: pre-render at build time — fast, SEO-friendly.
- **ISR (Incremental Static Regeneration)**: revalidate static pages periodically.
- ** Islands architecture**: mostly static with interactive islands (Astro).

## 3. Component-based design

Modern frontends are built from **components** — reusable UI units:

```jsx
function UserCard({ user }) {
  return (
    <div className="card">
      <h3>{user.name}</h3>
      <p>{user.email}</p>
    </div>
  );
}
```

Components encapsulate: markup (HTML/JSX), styles (CSS/CSS-in-JS), logic (JavaScript/TypeScript). Composition builds complex UIs from simple parts.

## 4. State management

State is data that changes over time — user input, API responses, UI state. Managing state is the core frontend challenge:

- **Local state**: component-level state (React `useState`, Vue `ref`).
- **Shared state**: state shared across components — props, context, stores.
- **Server state**: data from APIs — React Query, SWR, Apollo.
- **URL state**: state in URL (routing, filters).

### 4.1 State management solutions

- **React**: Context API, Redux, Zustand, Jotai, Recoil.
- **Vue**: Pinia (official), Vuex (legacy).
- **Angular**: RxJS, NgRx, signals.
- **Svelte**: built-in stores.

## 5. Routing

Client-side routing enables SPA navigation without page reloads:

```jsx
// React Router
<Route path="/users/:id" element={<UserProfile />} />
```

- **History API**: pushState/replaceState — URL changes without reload.
- **Nested routes**: hierarchical routing.
- **Route guards**: authentication/authorization checks.
- **Code splitting**: lazy-load route components.

## 6. Frameworks

### 6.1 React

- **Virtual DOM**: efficient updates — diff algorithm minimizes DOM changes.
- **Hooks**: `useState`, `useEffect`, `useContext` — functional component state.
- **Ecosystem**: largest — Next.js (SSR/SSG), React Native (mobile), countless libraries.
- **JSX**: HTML-like syntax in JavaScript.

### 6.2 Vue

- **Progressive**: can be used as library or framework.
- **Reactivity**: automatic dependency tracking — efficient updates.
- **Single-file components**: `.vue` files with template/script/style.
- **Nuxt**: SSR/SSG framework.

### 6.3 Angular

- **Opinionated**: full framework — routing, forms, HTTP, testing built-in.
- **TypeScript-first**: designed for TypeScript.
- **RxJS**: reactive programming — observables for async.
- **Enterprise**: used by large organizations.

### 6.4 Svelte

- **Compile-time**: no virtual DOM — compiles to vanilla JS.
- **Reactive**: assignments trigger updates automatically.
- **Small bundles**: less runtime overhead.
- **SvelteKit**: full framework with routing, SSR.

## 7. Performance optimization

- **Code splitting**: lazy-load routes/components — reduce initial bundle.
- **Tree shaking**: remove unused code.
- **Memoization**: `useMemo`, `useCallback`, `React.memo` — avoid unnecessary re-renders.
- **Virtual scrolling**: render only visible items for long lists.
- **Image optimization**: lazy loading, responsive images, modern formats (WebP/AVIF).
- **Bundle analysis**: webpack-bundle-analyzer, source-map-explorer.

## 8. Testing

- **Unit tests**: test individual components/functions — Jest, Vitest.
- **Component tests**: test component rendering/interaction — Testing Library.
- **E2E tests**: test full user flows — Playwright, Cypress.
- **Visual regression**: screenshot comparison — Percy, Chromatic.

## 9. The modern frontend stack

Typical modern frontend:

- **Framework**: React/Vue/Svelte/Angular.
- **Language**: TypeScript.
- **Styling**: CSS/Tailwind/styled-components.
- **State**: framework-specific or Redux/Zustand.
- **Routing**: React Router/Vue Router/Angular Router.
- **API**: fetch/axios + React Query/SWR.
- **Build**: Vite/Webpack/esbuild.
- **Testing**: Jest/Vitest + Testing Library + Playwright.

## 10. Summary

Frontend architecture has evolved from server-rendered MPAs to client-side SPAs with sophisticated state management, routing, and performance optimization. Component-based design, modern frameworks (React, Vue, Angular, Svelte), and TypeScript have made frontend development a distinct engineering discipline. Understanding frontend architecture means understanding how to build maintainable, performant, and accessible web applications — choosing the right patterns for the problem at hand.

## 11. Rendering models and reconciliation

The central performance question of any UI framework is: given that some state changed, which DOM operations must run to reflect it? Frameworks answer this with different rendering models.

### 11.1 The virtual DOM (React)

React keeps an in-memory tree of plain JavaScript objects — the virtual DOM (vDOM) — mirroring the real DOM. On each state change, React builds a new vDOM tree and *diffs* it against the previous one. The diff produces a minimal set of mutations applied to the real DOM.

The classic diff algorithm assumes:

1. **Different element types** at the same position → replace the subtree entirely.
2. **Same element type, different attributes** → update only the changed attributes.
3. **Same type with `key` props** → children are matched by key, not position.

Key insight: reconciliation is *not* guaranteed optimal. A naive positional diff of a list `[A, B, C]` → `[C, B, A]` without keys will update all three nodes rather than move them. Keys give React identity across renders. Rule of thumb: keys must be stable, unique, and derived from data identity — array indices are a common bug source because reordering corrupts stateful children.

React 16+ replaced the synchronous stack reconciler with **Fiber**, a linked-list representation of the work tree that enables:

- **Incremental rendering**: work can be paused and resumed between frames.
- **Priority scheduling**: urgent updates (typing) preempt non-urgent ones (background lists).
- **Error boundaries**: a subtree can fail without unmounting the whole app.

React 18 added **concurrent rendering**: `startTransition` marks updates as interruptible, `useDeferredValue` lets the UI keep showing stale-but-cheap content while a fresher render computes in the background, and `useSyncExternalStore` is the official hook for subscribing to external mutable stores (which underpins Zustand, Redux, and signals-like libraries).

### 11.2 Proxy-based reactivity (Vue 3)

Vue 3 dropped `Object.defineProperty` for JavaScript `Proxy`. A component's render function reads reactive state through proxies that record *which* properties were accessed during render (dependency tracking). When a tracked property is written, only components that depended on it re-render. This is a finer-grained dependency graph than React's whole-component re-render model: Vue can skip re-rendering entirely when a mutation touches nothing the component read.

Vue also ships a **compiler**: template expressions are compiled to optimized render functions at build time, so no runtime template parsing or vDOM diffing of static subtrees is needed. Static hoisting and patch flags let the compiler emit "this subtree never changes" hints.

### 11.3 Compile-time reactivity (Svelte, Solid)

Svelte compiles components to imperative vanilla JavaScript at build time. There is no virtual DOM and no runtime diffing — the compiler knows exactly which assignments affect which DOM nodes and emits surgical updates (`$$invalidate` calls). Solid.js uses fine-grained signals: each piece of state is a cell, and only expressions that read that cell re-execute. The result is runtime overhead approaching hand-written DOM code.

### 11.4 Comparison

| Model | Granularity | Runtime cost | Mental model |
|---|---|---|---|
| vDOM diff (React) | Component subtree | Medium | Declarative tree, implicit updates |
| Proxy reactivity (Vue) | Property-level deps | Low–medium | Declarative, automatic tracking |
| Compile-time (Svelte) | Node-level | Very low | Imperative-looking assignments |
| Signals (Solid, modern Vue/Angular) | Cell-level | Very low | Read/write graph |

No model is universally best. vDOM's component-level mental model scales to huge teams because re-renders are predictable; fine-grained models win on benchmarks but require understanding update propagation.

## 12. State management in depth

### 12.1 The data-flow contract

Almost every framework converges on **unidirectional data flow**: state lives in a store; actions/events describe changes; reducers or updaters compute the next state; the UI re-renders from state. This is the Flux architecture generalized. The payoff is debuggability: every mutation is a serializable action that can be logged, replayed, and time-traveled (Redux DevTools).

### 12.2 Redux anatomy

Redux formalizes the pattern as three parts:

- **Store**: single immutable state tree.
- **Actions**: plain objects `{ type: 'ADD_TODO', payload: ... }` describing *what happened*.
- **Reducers**: pure functions `(state, action) → state` describing *how state changes*.

Because reducers are pure, the same `(state, action)` always yields the same result — enabling deterministic replay and testing. Middleware (thunks, sagas, RTK Query) extends Redux to handle side effects without breaking reducer purity.

Modern Redux Toolkit reduces boilerplate dramatically: `createSlice` generates action creators and reducers from a "draft" object using Immer (which produces immutable updates via mutable-looking code).

### 12.3 Alternatives and when to use them

- **Context API / provide-inject**: built-in dependency injection. Fine for low-frequency values (theme, locale, auth user) but every `value` change re-renders all consumers — wrong tool for high-frequency state.
- **Zustand**: tiny (~1KB) external store with hooks API; selectors prevent unnecessary re-renders. Good default for medium apps.
- **Jotai / Recoil**: atom-based — state decomposed into small units with derived atoms (computed from others). Elegant for graph-shaped dependencies.
- **Signals (Angular, Qwik, Vue)**: fine-grained primitives where reading a signal inside a computed/effect creates the dependency edge automatically.
- **Server-state libraries (TanStack Query, SWR)**: not really state managers — they manage the *cache* of server data: fetching, deduplication, stale-while-revalidate, invalidation, optimistic updates.

Rule of thumb: colocate state with the component that owns it; lift only what multiple components genuinely share; never put server data in a client store when a query cache already handles it.

### 12.4 Normalization

Server data often arrives nested (`order.items[].product.category`). Storing it nested duplicates data and makes updates error-prone. Normalized stores flatten it into tables keyed by ID (à la a database): `orders`, `items`, `products` as separate maps with foreign keys. This trades query-time joins for cheap, consistent updates — the same trade-off relational databases make.

## 13. Data fetching on the client

### 13.1 The request lifecycle problem

A naive `fetch` in a component has classic failure modes:

- **Race conditions**: rapid filter changes fire parallel requests; an older, slower response can overwrite a newer one.
- **No deduplication**: two components mounting simultaneously issue identical requests.
- **No caching**: navigating away and back refetches everything.
- **Memory leaks**: setting state after unmount.

### 13.2 AbortController and request identity

```javascript
useEffect(() => {
  const controller = new AbortController();
  fetch(`/api/items?q=${query}`, { signal: controller.signal })
    .then(r => r.json())
    .then(setItems)
    .catch(e => { if (e.name !== 'AbortError') setError(e); });
  return () => controller.abort(); // cleanup on unmount/re-run
}, [query]);
```

The cleanup function aborts the in-flight request whenever `query` changes — the stale response never lands. Alternatively, tag each request with a monotonically increasing ID and discard responses whose ID isn't current.

### 13.3 Query caches

Libraries like TanStack Query treat server state as a cache with a defined lifecycle: each query has a key, data, `staleTime` (how long data is fresh), and `gcTime` (how long to keep unused data). On mount, cached data renders instantly while a background revalidation refreshes it — stale-while-revalidate at the application layer. Mutations can update the cache optimistically and roll back on failure.

### 13.4 REST vs GraphQL vs tRPC on the client

- **REST**: resource-oriented URLs, fixed response shapes. Simple, cacheable via HTTP, but over/under-fetching is common.
- **GraphQL**: client declares exact fields; one endpoint. Eliminates over-fetching and enables persisted queries, but requires a schema-aware toolchain and careful query cost control.
- **tRPC / typed RPC**: end-to-end TypeScript types shared between server and client — the compile-time contract replaces runtime validation. Popular in full-stack TS monorepos.

## 14. Modules, bundling, and the build pipeline

### 14.1 Module systems

- **ES Modules (ESM)**: static `import`/`export`, hoisted, statically analyzable — this analyzability is what enables tree shaking. Supported natively by browsers.
- **CommonJS (CJS)**: dynamic `require()`, synchronous, Node.js heritage. Cannot be tree-shaken because imports are computed at runtime.
- **Interop**: bundlers bridge the two; libraries shipping both formats (`"module"` + `"main"` fields) let modern builds pick ESM.

### 14.2 What bundlers do

A bundler (webpack, Rollup, esbuild, Vite's Rolldown lineage) performs: module resolution (following the import graph), transformation (TS→JS, JSX→JS, CSS modules), concatenation into fewer files, minification, and code splitting.

**Code splitting** is the architectural lever: dynamic `import()` creates separate chunks loaded on demand — typically per-route. The ideal initial bundle contains only the shell + the route the user actually lands on.

### 14.3 Vite vs webpack vs esbuild

- **Vite**: dev server serves native ESM unbundled (instant startup); production build delegates to Rollup/esbuild. The dominant choice for new projects.
- **webpack**: the incumbent — maximal plugin ecosystem, more configuration surface, slower dev HMR on large apps (mitigated by SWC/swc-loader and persistent caching).
- **esbuild / SWC / Rolldown**: Go/Rust-based transpilers — orders of magnitude faster than Babel/Terser, used as the workhorse inside other tools.

### 14.4 Module federation

Webpack's Module Federation (and similar systems) lets independently deployed apps share modules at runtime — the technical foundation of micro-frontends. An app can `import()` a remote component from another team's deployed bundle without a build-time dependency.

## 15. SSR, hydration, and islands in depth

### 15.1 Hydration and its pitfalls

SSR ships HTML that looks complete but has no event handlers. **Hydration** is the client-side pass that attaches listeners and builds the vDOM to match the server-rendered DOM. If the client's first render differs from the server HTML — clocks, random values, locale-dependent formatting, user-specific state — React reports a *hydration mismatch* and falls back to client rendering the subtree, losing the SSR benefit.

Mitigations: render user-specific content only after mount (`useEffect`), pass server-rendered data through a serialization boundary, and keep the first client render deterministic.

### 15.2 Streaming SSR

Rather than waiting for the whole page, frameworks can flush HTML progressively: shell first, then Suspense boundaries resolve and stream in as data arrives. The user sees meaningful content earlier; hydration proceeds boundary by boundary.

### 15.3 Islands architecture (Astro)

Static HTML is the default; interactive "islands" are the exception. A page of mostly-static content ships zero JavaScript except for the components explicitly marked interactive. This inverts the SPA model — instead of a JS app rendering static-looking content, a static page sprinkles in JS where needed. Ideal for content sites, docs, marketing pages.

### 15.4 Partial prerendering

Newer frameworks (Next.js PPR, and similar) combine static prerendering of the shell with dynamic holes filled per-request — getting static-file speed for 90% of the page while keeping dynamic regions fresh.

## 16. Error handling and resilience

### 16.1 Error boundaries

React's `componentDidCatch` / `getDerivedStateFromError` (and the newer `onCaughtError` root API) define *error boundaries*: components that catch render errors in their subtree and render a fallback UI instead of unmounting the entire app. Boundaries should be placed at meaningful recovery units — a failed widget shouldn't take down the whole page.

### 16.2 Suspense and async boundaries

`Suspense` lets a component declare "I need async data/resources; show this fallback until ready." Combined with code splitting (`React.lazy`), it turns chunk loading and data fetching into declarative boundaries with granular fallbacks.

### 16.3 Graceful degradation patterns

- **Retry with backoff** for transient API failures.
- **Offline queues** for mutations (outbox pattern).
- **Stale-while-error**: show cached data with an error badge rather than a blank screen.
- **Feature detection** before using bleeding-edge APIs; capability checks over browser sniffing.

## 17. Cross-cutting frontend concerns

### 17.1 Accessibility

Component frameworks must preserve semantic HTML: use real `<button>`/`<a>` elements rather than `<div onClick>`, maintain focus order, label form controls, respect `prefers-reduced-motion`, and expose ARIA only where semantics are insufficient. Component libraries (Radix, React Aria) encode these patterns once.

### 17.2 Internationalization (i18n)

Extract all user-visible strings into message catalogs keyed by locale; format dates/numbers/currency via `Intl` APIs rather than hand-rolled formatting; support RTL layout via logical CSS properties (`margin-inline-start` vs `margin-left`). ICU MessageFormat handles plurals and gendered grammar that simple `{{name}}` interpolation cannot.

### 17.3 Design systems and theming

Design tokens (color, spacing, typography scales) are the shared vocabulary between design and code. CSS custom properties make them runtime-switchable — the mechanism behind light/dark themes. Component libraries enforce consistency; tokens enforce consistency *across* libraries.

## 18. Micro-frontends

For very large organizations, a single SPA bundle becomes a coordination bottleneck. **Micro-frontends** decompose the UI into independently deployable apps — each owned by a team, built with its own framework, composed at runtime (usually via Module Federation or iframes/Web Components). The trade-offs mirror microservices: independent deploys and team autonomy vs. duplicated dependencies, version skew, and harder cross-cutting concerns (shared auth, design system). Micro-frontends pay off only at organizational scale; most apps should stay monolithic.

## 19. Exercises

1. **Reconciliation**: Given a React list without keys that reorders, trace which DOM operations the diff produces. Then add keys and compare.
2. **State design**: For a shopping cart with server-persisted items and local UI state (open/closed, quantity being edited), classify each piece of state as local, shared, or server state, and justify placement.
3. **Race conditions**: Write the AbortController version of a search-as-you-type hook, then implement the same guarantee with a request-ID guard. Compare.
4. **Hydration**: Identify three sources of server/client render mismatch in a typical page and describe fixes for each.
5. **Architecture decision**: A docs site with occasional interactive demos — choose among MPA, SPA, SSG, and islands architecture. Justify.

## 20. Further reading

- React documentation — *Rendering, Reconciliation, and the Fiber architecture* (react.dev).
- *Patterns.dev* — open-source catalog of frontend architecture patterns (state management, rendering, performance).
- Addy Osmani, *Learning JavaScript Design Patterns* and articles on rendering performance.
- Manning, *Fullstack D3* / *Fullstack React* for end-to-end SPA construction.
- Web.dev articles on rendering performance and Core Web Vitals for the pipeline side of this topic.
