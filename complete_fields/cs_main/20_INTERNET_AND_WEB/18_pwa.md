---
id: web-018
title: "Progressive Web Apps: Offline, Installable, and App-Like Web Experiences"
domain: internet_and_web
subdomain: web_platform
abstract: "PWAs as web applications with native-app capabilities: the PWA manifest, service workers for offline/caching, installability criteria, push notifications, background sync, and the PWA vs native app trade-offs."
keywords: [PWA, service worker, manifest, offline, installable, push notifications, background sync, app-like]
agent: agent_networks_web
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["W3C Service Workers specification", "W3C Web App Manifest specification", "web.dev PWA documentation", "Chrome PWA documentation"]
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/20_INTERNET_AND_WEB/18_pwa.md
document_type: document
last_reviewed: 2026-11-25
---

# Progressive Web Apps


## 1. What PWAs are

Progressive Web Apps (PWAs) are web applications that use modern browser capabilities to deliver app-like experiences: offline functionality, installability, push notifications, and native-app features — while remaining web apps (URLs, no app store required).

The "progressive" means they work for everyone — baseline functionality on any browser, enhanced features where supported.

## 2. The three pillars

### 2.1 Reliable (offline-first)

**Service Workers** intercept network requests and can serve cached content offline:

```javascript
// Service worker
self.addEventListener('fetch', (event) => {
  event.respondWith(
    caches.match(event.request).then((response) => {
      return response || fetch(event.request);
    })
  );
});
```

Service workers enable: offline caching, background sync, push notifications, request interception. They're the foundation of PWA reliability.

### 2.2 Fast

PWAs must be fast — performance is a requirement, not optional:

- **Code splitting**: lazy-load routes/features.
- **Caching**: Cache API for assets and data.
- **Optimized assets**: compressed images, minified code.
- **CDN**: edge caching for global performance.

### 2.3 Engaging (installable)

PWAs can be installed to the home screen/desktop — appearing like native apps:

- **Web App Manifest**: JSON file describing the app — name, icons, theme, start URL.
- **Service worker**: required for installability.
- **HTTPS**: required for service workers and installability.
- **Icons**: multiple sizes for different contexts.

## 3. The web app manifest

`manifest.json` describes the PWA to the browser/OS:

```json
{
  "name": "My App",
  "short_name": "MyApp",
  "start_url": "/",
  "display": "standalone",
  "background_color": "#ffffff",
  "theme_color": "#0066cc",
  "icons": [
    { "src": "/icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "/icon-512.png", "sizes": "512x512", "type": "image/png" }
  ]
}
```

Link it in HTML: `<link rel="manifest" href="/manifest.json">`.

## 4. Service workers in depth

Service workers are JavaScript programs that run in the background, separate from the page:

- **Lifecycle**: install → activate → fetch/message/sync/push events.
- **Caching strategies**: cache-first, network-first, stale-while-revalidate, cache-only.
- **Background sync**: queue requests when offline, sync when online.
- **Push notifications**: receive push messages even when app is closed.
- **Update management**: new service worker versions require careful handling — skipWaiting, clientsClaim.

## 5. Installability criteria

For a PWA to be installable:

- HTTPS (or localhost for development).
- Web app manifest with required fields.
- Service worker with fetch handler.
- Icons (192px and 512px minimum).
- Display mode: standalone, fullscreen, or minimal-ui.

Browsers show an install prompt when criteria are met — users can install to home screen/desktop.

## 6. PWA capabilities

Modern PWAs can access:

- **Push notifications**: even when app is closed.
- **Background sync**: sync data when connectivity returns.
- **Periodic background sync**: scheduled syncs (Chrome only).
- **File system access**: read/write local files (with permission).
- **Camera/microphone**: getUserMedia — with permission.
- **Geolocation**: with permission.
- **Badging**: app icon badge count.
- **Share target**: receive shared content from other apps.
- **Protocol handlers**: handle custom URL schemes.

## 7. PWA vs native apps

| Aspect | PWA | Native |
|---|---|---|
| Distribution | URL, no app store | App store |
| Installation | Browser prompt | App store install |
| Offline | Service worker caching | Built-in |
| Performance | Near-native (with optimization) | Native |
| Access | Browser APIs (limited) | Full device access |
| Updates | Instant (web deploy) | App store review |
| Platform | Cross-platform | Platform-specific |

PWAs excel at: content sites, e-commerce, media, tools — where web technologies suffice. Native apps still win for: games, AR/VR, complex hardware access, maximum performance.

## 8. PWA frameworks and tools

- **Workbox**: Google's library for service worker caching strategies.
- **next-pwa, vite-plugin-pwa**: PWA plugins for popular frameworks.
- **Nuxt PWA, SvelteKit PWA**: framework-specific PWA support.
- **Lighthouse**: audits PWA criteria — installability, performance.

## 9. Real-world PWAs

- **Twitter Lite**: fast, installable Twitter experience.
- **Starbucks**: order ahead PWA — works offline.
- **Spotify**: web player with PWA features.
- **Trivago, Pinterest**: installable web apps.
- **Uber**: web app with PWA features.

## 10. The PWA future

- **WebAPK**: Chrome on Android packages PWAs as APKs — near-native distribution.
- **iOS support**: improving but still limited (no push on iOS 16.4+ only).
- **Desktop PWAs**: Windows/macOS support improving.
- **Wasm + PWA**: compute-intensive PWAs approaching native performance.

## 11. Summary

PWAs bring native-app capabilities to the web: offline via service workers, installability via manifests, push notifications, and app-like experiences — without app store distribution. They're not a replacement for native apps but a pragmatic middle ground — web technologies with native-features where supported. Understanding PWAs means understanding that the web platform has matured enough to deliver app experiences while retaining the web's openness and universality.

## 12. The service worker lifecycle in depth

The service worker (SW) is a JavaScript worker with its own global scope (`self`), no DOM access, and its own event loop. Its lifecycle is the most misunderstood part of PWA development.

### 12.1 Registration and scope

```javascript
// page context
if ('serviceWorker' in navigator) {
  navigator.serviceWorker.register('/sw.js', { scope: '/' });
}
```

The SW script's URL determines its **scope** — by default it controls pages under its own directory. `/sw.js` controls `/`; `/app/sw.js` controls only `/app/*`. Scopes wider than the script location require a `Service-Worker-Allowed` response header. Only one active SW controls a given scope at a time.

### 12.2 Install → wait → activate

1. **install**: fired once when the browser downloads/parses the new SW script. The classic pattern precaches the app shell here (`caches.open('v1').addAll([...])`). Calling `skipWaiting()` inside install opts out of the waiting phase.
2. **waiting**: if an old SW is still active, the new one waits. `self.skipWaiting()` or `clients.claim()` on the new worker can force activation.
3. **activate**: fired when the SW takes control. The standard cleanup step deletes caches from older versions. `self.clients.claim()` makes the new SW control already-open pages immediately.

The **update flow** is the classic footgun: a new `sw.js` deploys in the background while users keep running the old version. On next load the new SW installs and waits; the page must detect `registration.waiting` and either prompt the user ("new version available — reload?") or auto-reload after `controllerchange`. Libraries like `workbox-window` wrap this dance.

### 12.3 Fetch interception

Once active, the SW's `fetch` listener sees every request from controlled pages *before* it hits the network. `event.respondWith(promise)` replaces the default network fetch — the promise can resolve from cache, network, or synthesized response. Requests not intercepted pass through untouched.

Important subtleties:

- The SW only intercepts requests from pages it *controls*. The first load after registration is uncontrolled until `clients.claim()` or a reload.
- Non-GET requests are interceptable but caching POST responses is almost never correct.
- Requests for cross-origin resources are intercepted too, but opaque responses (`mode: 'no-cors'`) have status 0 and limited introspection — cache them deliberately, not accidentally.

### 12.4 Message passing

Pages and the SW communicate via `postMessage` on `navigator.serviceWorker.controller` / `self.clients`. Typical uses: "skip waiting and reload" buttons, pushing fresh config to the SW, asking the SW whether it's online-capable. `MessageChannel` ports give two-way request/response inside the handler.

### 12.5 Navigation preload

By default, a navigation request waits for the SW's `fetch` handler to run before the network request starts — the SW is on the critical path. **Navigation preload** (`registration.navigationPreload.enable()`) lets the browser start the navigation fetch in parallel with SW startup; the handler can consume `event.preloadResponse` to avoid double-fetching. Worth enabling on cold navigations where the SW startup cost is noticeable.

## 13. Caching strategies in depth

The SW's power is choosing *per request* how to satisfy it. Standard strategies:

### 13.1 Cache-first (cache, fallback to network)

```javascript
event.respondWith(
  caches.match(event.request).then(hit => hit || fetch(event.request))
);
```

Best for **immutable assets**: hashed JS/CSS bundles, versioned fonts, images with content-hash filenames. The response never changes, so once cached it never needs revalidation — fastest possible repeat loads. Rule: only use for URLs that are guaranteed immutable; otherwise you'll serve stale content forever.

### 13.2 Network-first (network, fallback to cache)

```javascript
event.respondWith(
  fetch(event.request).then(res => {
    const copy = res.clone();
    caches.open('runtime').then(c => c.put(event.request, copy));
    return res;
  }).catch(() => caches.match(event.request))
);
```

Best for **mutable content the user just asked for**: API GETs, HTML documents, avatars. Freshness first; offline gets the last-known copy. Always `clone()` before putting in cache — a response body can only be consumed once.

### 13.3 Stale-while-revalidate

```javascript
event.respondWith(
  caches.open('runtime').then(cache =>
    cache.match(event.request).then(cached => {
      const fetchPromise = fetch(event.request).then(res => {
        cache.put(event.request, res.clone());
        return res;
      });
      return cached || fetchPromise; // cached instantly, network refreshes cache
    })
  )
);
```

The performance sweet spot for content that tolerates brief staleness: return the cached copy *immediately* while the network fetch updates the cache for next time. Used for non-critical API data, article bodies, feed items. The user always sees something fast; staleness is bounded by one request.

### 13.4 Cache-only / network-only

Cache-only serves exclusively from cache (e.g., offline-only document stores). Network-only bypasses the SW entirely — rare, but useful for requests that must never be cached (e.g., auth endpoints) as an explicit statement rather than an accident.

### 13.5 Time-based and hybrid strategies

Production SWs compose strategies: cache-first for `/_next/static/*` and `/assets/*`, stale-while-revalidate for `/api/*`, network-first for navigations, cache-only for the app shell. Workbox's `registerRoute` + strategy presets (`CacheFirst`, `NetworkFirst`, `StaleWhileRevalidate`, `NetworkOnly`) encode these recipes declaratively, including expiration (`maxEntries`, `maxAgeSeconds`) and cacheable-response plugins (only cache status 200).

## 14. Installability and the browser matrix

### 14.1 Manifest fields that matter

Beyond the basics shown earlier:

- `id`: stable app identity — changing it orphans installed apps and their storage. Set it deliberately once.
- `scope` / `start_url`: what URLs the installed app "owns." Deep links inside the scope open in the app, not the browser.
- `display: standalone` vs `fullscreen` vs `minimal-ui`: chrome (URL bar) presence.
- `orientation`, `categories`, `shortcuts`: launch options on the home screen.
- `screenshots` + `description`: richer install dialogs on supporting platforms.
- `share_target`, `file_handlers`, `protocol_handlers`: OS-level integration points.
- `edge_side_panel`, `launch_handler`: newer desktop integration fields.

Icons need multiple sizes (`192`, `512`, plus `maskable` variants with safe-zone padding — maskable icons get cropped to circles/squircles, so keep the critical art inside the center ~80%).

### 14.2 Browser support reality

| Feature | Chrome/Edge (Android+desktop) | Safari (iOS/macOS) | Firefox |
|---|---|---|---|
| Install prompt | Full | Manual "Add to Home Screen" (no auto prompt historically) | Limited install UX |
| Push | Full | iOS 16.4+ only, requires installed-to-homescreen PWA | Behind flag / limited |
| Background sync | Yes | No | Limited |
| Periodic sync | Yes | No | No |
| File System Access | Partial | Partial | Limited |

Safari remains the constraint: iOS PWAs get push only when added to the home screen, have no background sync, and historically lacked reliable standalone-mode behaviors. Design push-reliant features with this matrix in mind — a "progressive" enhancement that simply doesn't fire on unsupported platforms.

### 14.3 WebAPK and desktop packaging

On Android, Chrome can package an installed PWA as a **WebAPK** — a real APK generated from the manifest, giving it its own entry in the app drawer, task-switcher card, and (for supporting apps) intent-filter handling, without Play Store review. On desktop, Edge and Chrome produce `.appx`-style or app shortcuts; PWAs appear in OS app lists and support window controls.

## 15. PWA capabilities in depth

### 15.1 Push notifications

The push pipeline: app server → browser vendor push service (FCM for Chrome, Mozilla's autopush, Apple Push for Safari) → SW `push` event → `showNotification()`. The server never talks to the device directly; it authenticates to the push service with VAPID keys (application-server keys the browser verifies). Payloads are encrypted end-to-end between your server and the SW.

Key facts:

- The SW must be *installed* to receive push — no page context needed.
- `pushsubscription` objects (endpoint URL + keys) are stored server-side per user/device.
- Notifications are throttled/rate-limited by the platform; payload size limits apply (~4KB typical).
- Permission UX matters: request on user gesture after demonstrating value, never on first load.

### 15.2 Background Sync

`registration.sync.register('sync-todos')` asks the browser to fire a `sync` event in the SW when connectivity returns. One-shot sync is broadly supported; **periodic background sync** (cron-like, e.g., refresh content every 12h) is Chromium-only and subject to engagement heuristics — browsers grant it more readily to apps the user actually uses.

### 15.3 Badging, share target, protocol handlers

- **Badging API**: `navigator.setAppBadge(n)` puts a count on the installed icon — used for unread counts.
- **Share Target**: manifest `share_target` lets other apps "share to" your PWA; the SW handles `fetch` events with shared data.
- **Protocol handlers**: `web+myapp:` URLs open your PWA — requires user confirmation and HTTPS.
- **File Handling API**: `file_handlers` in the manifest lets the OS open specific file types in your PWA.

### 15.4 Storage in PWAs

Cache API is for *response* objects (Request/Response pairs) — it's a cache, not a database. For structured data use IndexedDB (via wrappers like `idb`, Dexie, or localForage). `navigator.storage.persist()` requests durable storage (eviction protection); `navigator.storage.estimate()` reports quota. Storage is per-origin — installed PWAs keep their origin's storage.

## 16. Debugging and testing PWAs

- **Chrome DevTools → Application tab**: manifest inspection, service worker lifecycle controls (update on reload, bypass for network), Cache Storage viewer, IndexedDB explorer, push simulation.
- **Lighthouse PWA audit**: checks installability criteria and best practices (though note the audit has been de-emphasized in recent Lighthouse versions as installability heuristics changed).
- **`chrome://serviceworker-internals`**: low-level SW state across all sites.
- **Test offline honestly**: DevTools network throttling + "Offline" checkbox; airplane mode on real devices. Test the *update flow* explicitly — deploy a new SW and verify clients get the refresh prompt.
- **Field testing**: real devices on real networks reveal SW timing issues lab tests miss — SW startup adds latency to every controlled fetch.

## 17. PWA vs hybrid vs native — the decision space

A third option sits between PWA and fully native: **hybrid wrappers** (Capacitor, Cordova, React Native WebView shells). They run web code in a native container with bridge APIs to device features. Compared to PWAs they get deeper hardware access (Bluetooth LE, NFC, background location, App Store distribution) at the cost of app-store review cycles, wrapper maintenance, and duplicated platform plumbing. PWAs win when: content-centric apps, frequent updates, no-store-distribution requirement, or teams without native skills. Hybrid wins when: must be in app stores, deep device APIs, or offline-first with heavy local compute. Native wins for: max performance (games, AR), OS-level integrations, or platform-specific UX expectations.

## 18. Exercises

1. **Lifecycle trace**: Deploy v1 of a SW that precaches `/`, then deploy v2 with a new cache name. Walk through install/wait/activate and write the page-side code that detects `waiting` and offers a reload.
2. **Strategy selection**: For each of — hashed bundle JS, `/api/user` profile, article HTML, avatar image — pick a caching strategy and justify it.
3. **Manifest audit**: Take any website, write a complete `manifest.json` for it including `id`, `scope`, maskable icons, and shortcuts. Identify what install UX each browser would show.
4. **Push design**: Sketch the end-to-end push flow for "order shipped" notifications: subscription storage, VAPID key handling, SW push handler, and notification click routing.
5. **Failure analysis**: A user reports the PWA shows day-old data after coming back online. Which strategy is misconfigured and what's the fix?

## 19. Further reading

- *Progressive Web Apps* by Kyle Simpson (O'Reilly) — the definitive deep dive.
- web.dev's PWA learning path and Workbox documentation (developers.google.com/web/tools/workbox).
- W3C specifications: Service Workers, Web App Manifest, Push API.
- "Can I use" / MDN compat tables for the browser-support matrix.
- Chrome's WebAPK documentation for Android packaging details.

## 20. Offline-first design patterns

"Offline support" is often misunderstood as "cache the app shell." A genuinely offline-capable PWA designs for three distinct states:

### 20.1 The three states

- **Online, fresh**: normal operation; network-first for mutable data.
- **Online, stale**: cached content shown instantly while revalidation runs in the background — stale-while-revalidate at the UX layer too, not just the SW layer.
- **Offline**: cached content plus queued mutations. The UI must communicate degraded state honestly — an "offline" badge, disabled features that can't work, and clear feedback that queued actions haven't completed.

### 20.2 The outbox pattern for mutations

When a user performs an action offline — posts a comment, places an order — the mutation can't reach the server. The outbox pattern stores it locally (IndexedDB queue), shows the user an optimistic "pending" state, and replays queued mutations when connectivity returns. Ordering matters: a FIFO queue preserves causal order; conflicts (two devices edited the same record) need last-write-wins or explicit merge strategies — there's no free lunch, and pretending otherwise produces silent data loss.

### 20.3 Conflict resolution reality check

CRDTs (conflict-free replicated data types) solve collaborative-editing conflicts automatically but add complexity and storage overhead — appropriate for documents, overkill for most apps. For typical apps, the pragmatic choices are: server-authoritative with last-write-wins, version vectors for detecting (not resolving) conflicts, or simply surfacing "this changed elsewhere — reload?" to the user.

### 20.4 Offline UX checklist

- Every screen renders something meaningful offline — no blank "you're offline" dead ends for read paths.
- Mutations are visibly queued, not silently dropped or fake-confirmed.
- Sync state is observable: a persistent indicator showing pending count and last-sync time.
- The app recovers gracefully: when connectivity returns, sync completes without user intervention and the UI reflects final server state.
- Storage pressure is handled: caches evict gracefully, IndexedDB quota errors are caught.

## 21. Security considerations specific to PWAs

- **HTTPS everywhere**: non-negotiable — SWs only register on secure origins (localhost excepted for development).
- **Scope isolation**: a SW at `/` controls the entire origin — a vulnerable SW is a persistent XSS-equivalent. Serve SW scripts with strict CSP and never cache SW scripts themselves aggressively.
- **Cache poisoning**: cached responses are same-origin only by default, but opaque cross-origin responses cached carelessly can leak data across users on shared devices. Use `Vary` correctly and avoid caching authenticated responses in shared caches.
- **Push payload hygiene**: notification content comes from your server — treat it as untrusted rendering context; never inject unsanitized HTML into notifications.
- **Update integrity**: because SW updates change what code runs for all users, treat SW deployment with the same rigor as server deploys — versioned cache names, staged rollouts, and rollback plans.
