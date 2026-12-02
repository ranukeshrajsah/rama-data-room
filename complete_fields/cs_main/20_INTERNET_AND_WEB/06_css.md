---
id: web-006
title: "CSS: Cascading Style Sheets — Selectors, Layout, and Modern Features"
domain: internet_and_web
subdomain: web_fundamentals
abstract: "CSS as the web's styling language: selector specificity and the cascade, the box model, layout systems (Flexbox, Grid), responsive design, modern features (custom properties, container queries, nesting), and CSS architecture at scale."
keywords: [CSS, selectors, cascade, box model, Flexbox, Grid, responsive design, custom properties, container queries]
agent: agent_networks_web
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources: ["WHATWG CSS specifications", "MDN CSS reference", "CSS-Tricks guides", "W3C CSS Working Group"]
evidence_class: officially_specified
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/20_INTERNET_AND_WEB/06_css.md
document_type: document
last_reviewed: 2026-11-25
---

# CSS: Cascading Style Sheets

## 1. CSS's role

CSS (Cascading Style Sheets) controls the visual presentation of HTML — colors, fonts, spacing, layout, animations. It separates content (HTML) from presentation (CSS), enabling consistent styling across pages and responsive design.

## 2. Selectors and the cascade

CSS rules match HTML elements via **selectors** and apply **declarations**:

```css
/* Type selector */
p { color: blue; }

/* Class selector */
.highlight { background: yellow; }

/* ID selector */
#main { font-size: 2em; }

/* Descendant selector */
article p { margin: 1em; }

/* Pseudo-class */
a:hover { text-decoration: underline; }

/* Attribute selector */
input[type="email"] { border: 1px solid gray; }

/* Universal selector */
* { box-sizing: border-box; }
```

### 2.1 Specificity

When multiple rules match, the cascade decides:

1. **Origin and importance**: user agent < user < author < author !important < user !important.
2. **Specificity**: inline style > ID > class/attribute/pseudo-class > type/pseudo-element.
3. **Source order**: later rules win at equal specificity.

Specificity is calculated as (a,b,c): a = ID count, b = class/attribute/pseudo-class count, c = type/pseudo-element count. `#id .class p` = (1,1,1) beats `.class .class p` = (0,2,1).

### 2.2 The cascade layers

CSS Cascade Layers (`@layer`) provide explicit priority ordering — useful for large codebases to avoid specificity wars:

```css
@layer reset, components, utilities;
@layer components { /* component styles */ }
@layer utilities { /* utility classes */ }
```

## 3. The box model

Every HTML element is a rectangular box:

```
+---------------------------+
|         margin            |
|  +---------------------+  |
|  |       border        |  |
|  |  +---------------+  |  |
|  |  |    padding    |  |  |
|  |  |  +---------+  |  |  |
|  |  |  | content |  |  |  |
|  |  |  +---------+  |  |  |
|  |  +---------------+  |  |
|  +---------------------+  |
+---------------------------+
```

- **content**: the actual content area.
- **padding**: space between content and border.
- **border**: the element's border.
- **margin**: space outside the border (collapses between elements).

`box-sizing: border-box` makes width/height include padding and border — the modern default recommendation (prevents layout surprises).

## 4. Layout systems

### 4.1 Normal flow

Default block/inline layout — elements stack vertically (block) or flow inline (inline). Floats (legacy) and positioning (`position: relative/absolute/fixed/sticky`) provide limited control.

### 4.2 Flexbox

One-dimensional layout — rows or columns:

```css
.container {
  display: flex;
  flex-direction: row;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
}
```

Flex properties: `flex-direction`, `justify-content`, `align-items`, `flex-wrap`, `flex-grow/shrink/basis`, `gap`. Ideal for navigation bars, card layouts, centering.

### 4.3 CSS Grid

Two-dimensional layout — rows and columns:

```css
.grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  grid-template-rows: auto 1fr;
  gap: 1rem;
}
```

Grid properties: `grid-template-columns/rows`, `grid-column/row` (span), `grid-area`, `gap`, `fr` units (fractions of available space). Ideal for page layouts, dashboards, complex grids.

## 5. Responsive design

CSS enables responsive design — layouts that adapt to screen size:

```css
/* Media queries */
@media (max-width: 768px) {
  .sidebar { display: none; }
}

/* Container queries (modern) */
.card-container {
  container-type: inline-size;
}
@container (max-width: 400px) {
  .card { flex-direction: column; }
}
```

- **Viewport meta tag**: `<meta name="viewport" content="width=device-width, initial-scale=1">` — required for mobile.
- **Relative units**: `%`, `em`, `rem`, `vw`, `vh` — scale with context.
- **Fluid layouts**: `clamp()`, `min()`, `max()` for flexible sizing.
- **Container queries**: style based on container size, not viewport — enables component-driven responsive design.

## 6. Modern CSS features

- **Custom properties (CSS variables)**: `--primary-color: #0066cc;` used as `var(--primary-color)` — theming and runtime values.
- **Nesting**: `& .child { }` inside parent rule — reduces repetition.
- **`:has()`**: parent selector — `.card:has(img) { }` — powerful for conditional styling.
- **Logical properties**: `margin-inline-start` instead of `margin-left` — RTL/language-agnostic.
- **Subgrid**: nested grids that align to parent tracks.
- **Scroll-driven animations**: `animation-timeline: scroll()` — CSS-only scroll animations.

## 7. CSS architecture

At scale, CSS needs architecture:

- **Methodologies**: BEM (Block Element Modifier), OOCSS (Object-Oriented), SMACSS, utility-first (Tailwind).
- **Preprocessors**: Sass/SCSS, Less — variables, nesting, mixins (compile to CSS).
- **PostCSS**: plugin pipeline — autoprefixer, nesting, custom properties.
- **CSS-in-JS**: styled-components, Emotion — JavaScript-generated CSS (controversial — runtime cost vs colocation benefits).
- **Tailwind CSS**: utility-first framework — composes styles from utility classes.

## 8. Performance

- **Critical CSS**: inline above-the-fold styles, defer the rest.
- **Minification**: remove whitespace/comments.
- **Caching**: long cache lifetimes for static CSS.
- **Avoid**: expensive selectors (`*`, deep descendant), excessive animations, layout thrashing.

## 10. CSS frameworks and preprocessors

The CSS ecosystem includes tools that extend or simplify styling:

- **Preprocessors**: Sass/SCSS (variables, nesting, mixins), Less — compile to CSS.
- **PostCSS**: plugin pipeline — autoprefixer, nesting, custom properties, minification.
- **CSS-in-JS**: styled-components, Emotion — JavaScript-generated CSS (controversial — runtime cost vs colocation).
- **Utility frameworks**: Tailwind CSS — compose styles from utility classes.
- **Component frameworks**: Bootstrap, Material UI — pre-built components.

The choice depends on project size, team preferences, and performance requirements.

## 11. Summary

CSS is the web's styling language — selectors match elements, the cascade resolves conflicts, the box model defines geometry, and layout systems (Flexbox, Grid) arrange content. Modern features (custom properties, container queries, nesting) have made CSS more powerful and maintainable. Understanding CSS means understanding that it controls presentation while HTML controls structure — and that the cascade, specificity, and layout interact in ways that require systematic thinking.

## 12. The cascade and specificity in depth

The cascade determines which declaration wins when multiple rules apply:

- **Origin and importance**: user-agent styles < user styles < author styles; `!important` inverts within each origin; inline styles beat selectors (unless `!important`).
- **Specificity**: inline styles (1,0,0,0) > ID selectors (0,1,0,0) > class/attribute/pseudo-class (0,0,1,0) > element/pseudo-element (0,0,0,1). Specificity is calculated per selector, summed — `#nav .item.active` = 1 ID + 2 classes = (0,1,2,0).
- **Source order**: equal specificity → later rule wins.
- **Inheritance**: some properties inherit (color, font, line-height); others don't (margin, padding, border, width). `inherit`, `initial`, `unset`, `revert` keywords control this explicitly.

The cascade's complexity is why methodologies exist: BEM (Block Element Modifier), utility-first (Tailwind), CSS-in-JS — all attempts to make specificity predictable. The modern answer: **CSS layers** (`@layer`) — explicit cascade layers that override specificity — plus custom properties for theming.

## 13. Layout systems: Flexbox and Grid

Modern CSS layout is two-dimensional and powerful:

- **Flexbox** (one-dimensional): `display: flex` — items in a row or column; `justify-content` (main axis), `align-items` (cross axis), `flex-grow`/`shrink`/`basis` for sizing; `gap` for spacing. Ideal for component internals, nav bars, card layouts.
- **Grid** (two-dimensional): `display: grid` — rows and columns simultaneously; `grid-template-columns/rows`, `grid-area`, `fr` units (fractions of available space), `minmax()`, `auto-fill/auto-fit` for responsive grids without media queries. Ideal for page layouts, dashboards, galleries.
- **Container queries**: style based on the *container's* size, not viewport — components that adapt to their context (sidebar vs main content) regardless of screen size.
- **Multi-column**: `column-count`/`column-width` — newspaper-style flowing text.

The mental model: Flexbox for "arrange items along one axis" (component-level), Grid for "define the page structure" (layout-level), and they compose — a Grid page containing Flexbox components is the standard architecture.

## 14. Responsive design and modern CSS features

The web's layout must adapt to any viewport:

- **Media queries**: `@media (max-width: 768px)` — viewport-based breakpoints; `prefers-color-scheme`, `prefers-reduced-motion`, `hover`/`pointer` media features for adaptive design.
- **Fluid units**: `vw`/`vh` (viewport), `rem`/`em` (font-relative), `clamp()` (min-max fluid sizing), `min()`/`max()` — replace fixed pixels with proportional sizing.
- **Custom properties**: `--color-primary: #0066cc` — CSS variables for theming, dark mode (`prefers-color-scheme` + variable swap), and runtime theming (JS can set properties).
- **Nesting**: `& .child` inside parent rules — modern CSS preprocessors' killer feature, now native (CSS Nesting Module).
- **`:has()`**: parent selector — style based on descendants ("highlight card when it contains an error") — the most requested CSS feature, finally shipped.
- **View transitions**: `document.startViewTransition()` — animate between DOM states for SPA navigation — the View Transitions API brings native-app feel to the web.

## 15. The cascade in depth: origin, importance, and layers

The cascade is not just specificity — it is a layered sorting algorithm defined precisely by CSS Cascading and Inheritance Level 5. The full sorting order, from lowest to highest priority:

1. **User-agent declarations** (browser defaults)
2. **User declarations** (browser settings, e.g., enlarged text)
3. **Author declarations** in `@layer` blocks, ordered by layer declaration order
4. **Unlayered author declarations** (these beat all layered ones)
5. **`!important` declarations**, in reverse order of the above (user-agent important < user important < author important)
6. **Inline styles** (treated as highest specificity within their origin)
7. **CSS animations/transitions** (transitions override normal declarations during animation)

Within each layer, the tiebreakers are specificity (ID > class > type), then source order. `@layer` changes this: a rule in an earlier layer loses to a rule in a later layer regardless of specificity — `@layer base { #id { color: red } }` loses to `@layer theme { p { color: blue } }` even though the ID selector is more specific. This is the modern answer to specificity wars: instead of fighting `!important`, you organize your cascade into explicit layers (reset → base → components → utilities) and let layer order do the work.

## 16. Units and computed values

CSS values resolve through a pipeline: specified value → computed value → used value → actual value. Understanding this explains many "why is my layout wrong" mysteries:

- **Absolute units**: `px` (1/96 inch), `pt`, `in`, `cm`, `mm`, `q` — fixed physical sizes.
- **Font-relative**: `em` (relative to element's font-size), `rem` (relative to root font-size) — scale with typography.
- **Viewport-relative**: `vw`, `vh`, `vmin`, `vmax`, `svw`/`svh` (small), `lvw`/`lvh` (large), `dvw`/`dvh` (dynamic) — the `s/l/d` variants handle mobile browser chrome.
- **Container-relative**: `%` (of containing block), `cqw`/`cqh`/`cqi`/`cqb` (container query units) — relative to the nearest container.
- **Functions**: `calc()` (arithmetic), `clamp()` (min/max bounds), `min()`/`max()`, `var()` (custom properties).

The `em`/`rem` distinction matters enormously: `em` compounds through nested elements (1.2em inside 1.2em becomes 1.44×), while `rem` always references the root — predictable. This is why modern CSS uses `rem` for most sizing and reserves `em` for component-internal proportional scaling.

## 17. Flexbox and Grid: when to use which

The two layout systems are complementary, not competing:

**Flexbox** is for one-dimensional distribution — items along a single axis (row or column). Its mental model is "distribute space among siblings": `justify-content` controls main-axis distribution, `align-items` controls cross-axis alignment, `flex-grow`/`flex-shrink`/`flex-basis` control sizing. Use it for: navigation bars, button groups, card internals, centering a single item, form layouts.

**Grid** is for two-dimensional structure — rows and columns simultaneously. Its mental model is "define the page skeleton": `grid-template-columns`/`rows` define tracks, `grid-area`/`grid-column`/`grid-row` place items, `fr` units distribute free space, `minmax()`/`auto-fill`/`auto-fit` create responsive tracks without media queries. Use it for: page layouts, dashboards, galleries, anything with both row and column structure.

They compose naturally: Grid defines the page structure (header / sidebar / main / footer), Flexbox handles component internals (nav items, card headers, button groups). The standard architecture is "Grid for layout, Flexbox for components" — and CSS Grid's `subgrid` allows nested components to align to the parent's tracks.

## 18. The box model and layout context in depth

Every element generates a box, but the box's behavior depends on context:

- **Block-level boxes** (`display: block`, `flex`, `grid`): take full available width, stack vertically. `width`/`height` apply.
- **Inline boxes** (`display: inline`): flow with text, ignore `width`/`height`, respect `line-height`/`vertical-align`. Cannot contain block elements.
- **Inline-block**: inline flow but respects `width`/`height` — useful for icons, buttons in text.
- **Flex items**: children of a flex container become flex items — their `display` is blockified, and flex properties apply.
- **Grid items**: children of a grid container become grid items — placed in grid cells, `display` blockified.

The containing block concept is crucial: percentage widths, `position: absolute`, and `em`/`rem` all resolve against specific ancestors. `position: fixed` is relative to the viewport (unless transformed); `position: absolute` is relative to the nearest positioned ancestor; `position: sticky` is relative to its scroll container. Understanding containing blocks explains most "why did my element go there" mysteries.

## 19. Modern features: container queries, `:has()`, and scroll-driven animations

The three most transformative recent CSS additions:

**Container queries** (`container-type`, `@container`) style elements based on their *container's* size, not the viewport. This enables truly reusable components — a card that adapts to its sidebar vs main content slot regardless of screen size. The pattern: mark a wrapper as `container-type: inline-size`, then `@container (max-width: 400px) { ... }` inside. This replaces the viewport-based media query for component-level responsiveness.

**`:has()`** (the "parent selector") styles an element based on its descendants: `.card:has(img) { }`, `form:has(input:invalid) { }`. It enables state-driven styling without JavaScript — highlight a card containing an error, style a form with missing required fields, show/hide elements based on content. It was the most-requested CSS feature for a decade.

**Scroll-driven animations** (`animation-timeline: scroll()`, `view()`) tie animations to scroll position or element visibility — parallax, progress bars, reveal-on-scroll — without JavaScript. Combined with `@keyframes` and `animation-range`, this enables sophisticated scroll effects purely in CSS.

## 20. CSS performance: what actually matters

CSS performance is mostly about **rendering cost**, not file size (though that matters too):

- **Selector efficiency**: the rightmost selector is matched first, then ancestors are checked. `div.card .title` is fine; `.title div.card` is backwards. Avoid universal selectors (`*`), deep descendant chains, and `:nth-child` on large lists.
- **Layout vs paint vs composite**: properties that trigger layout (width, height, margin, padding, display) are expensive; properties that trigger paint (color, background, border) are medium; properties that trigger only compositing (transform, opacity) are cheap. Prefer `transform`/`opacity` animations over layout-affecting ones.
- **Containment**: `contain: layout paint` or `content-visibility: auto` isolate subtrees — the browser can skip rendering offscreen content entirely.
- **Critical CSS**: inline above-the-fold styles, defer the rest — reduces first paint time.
- **Minification and compression**: whitespace removal, gzip/brotli — standard practice.

The modern performance model: CSS is rarely the bottleneck if you avoid layout thrashing (interleaved DOM reads/writes) and prefer compositor-friendly animations. The real cost is usually in JavaScript and network — CSS is the victim, not the cause.

## 21. Exercises

1. **Specificity puzzle.** Given these rules, determine which color wins for `<div id="a" class="x y"><p class="z">text</p></div>`: `#a p { color: red }`, `.x .y p { color: blue }`, `div p { color: green }`, `p.z { color: purple }` (later in source). Then rewrite using `@layer` to achieve the same result more maintainably.

2. **Layout design.** Design a responsive dashboard layout using CSS Grid: sidebar (collapsible), header, main content area, and a card grid. Write the grid-template for desktop and mobile. Explain your `fr` and `minmax()` choices.

3. **Container query component.** Build a reusable card component that adapts its layout based on its container width (not viewport). Use container queries to switch between horizontal and vertical layouts. Test it in different contexts.

4. **Performance audit.** Take a CSS file and identify: expensive selectors, layout-thrashing patterns, missing `contain`, unoptimized animations. Rewrite the worst offenders.

5. **Theming exercise.** Implement dark mode using CSS custom properties and `prefers-color-scheme`. Add a manual toggle that overrides the media query. Explain the cascade order and how `!important` could break it.

## 22. Further reading

- MDN CSS reference — authoritative property documentation.
- "CSS: The Definitive Guide" by Eric Meyer — comprehensive reference.
- CSS-Tricks guides — practical patterns and examples.
- "Every Layout" (every-layout.dev) — modern layout patterns.
- web.dev CSS articles — performance and modern features.
- W3C CSS specifications — the formal standards.

## 23. CSS preprocessors and the build step

Before native CSS gained variables, nesting, and modern features, preprocessors filled the gap:

- **Sass/SCSS**: variables (`$color`), nesting, mixins (`@mixin`), functions, `@extend` — compiled to CSS. The most feature-rich preprocessor.
- **Less**: similar to Sass but with lazy evaluation and JavaScript-like expressions.
- **PostCSS**: not a preprocessor but a plugin pipeline — runs on plain CSS and applies transformations via plugins (autoprefixer, nesting, custom properties polyfill, minification).

Modern CSS has absorbed most preprocessor features natively: custom properties replace Sass variables, nesting is native, `calc()`/`min()`/`max()`/`clamp()` replace Sass functions. The remaining reasons to use preprocessors: build-time constants, complex mixins, legacy browser support (via PostCSS autoprefixer), and team familiarity.

**CSS-in-JS** (styled-components, Emotion) generates CSS from JavaScript — colocation of styles and components, dynamic theming, dead-code elimination. The tradeoffs: runtime cost (styles injected at runtime), debugging complexity (generated class names), and SSR challenges. The modern trend is back toward static CSS (Tailwind, vanilla-extract) for performance and simplicity.

## 24. CSS architecture at scale

Large codebases need systematic CSS architecture:

- **BEM (Block Element Modifier)**: `.block__element--modifier` — flat, predictable naming; avoids specificity wars by convention.
- **Utility-first (Tailwind)**: compose styles from atomic utility classes — `class="flex items-center justify-between p-4"` — no custom CSS, consistent design tokens.
- **CSS Modules**: scoped class names per component — `.card_title_hash` — prevents collisions without naming conventions.
- **Design tokens**: CSS custom properties as the single source of truth for colors, spacing, typography — enables theming and consistency.

The architecture choice depends on team size, project complexity, and performance requirements. Small projects can use plain CSS; large teams benefit from methodology or utility-first frameworks; design systems need tokens and component libraries.

## 25. Exercises (continued)

6. **Preprocessor migration.** Take a Sass file using variables, mixins, and nesting. Rewrite it in modern CSS using custom properties, native nesting, and `calc()`. Identify which features still require a preprocessor.

7. **Architecture comparison.** Implement the same component (e.g., a card with title, image, and button) in three ways: BEM, Tailwind utilities, and CSS Modules. Compare verbosity, maintainability, and specificity behavior.

8. **Performance profiling.** Use Chrome DevTools Performance tab to profile a page's rendering. Identify: style recalculation time, layout time, paint time, and any forced synchronous layouts. Optimize the worst offender.

9. **CSS essay.** Write a 500-word essay on "CSS is hard." Address: the cascade's complexity, browser inconsistencies, the learning curve, and why modern features (Grid, custom properties, container queries) have made it more tractable.

## 26. Further reading (continued)

- "CSS Secrets" by Lea Verou — advanced CSS techniques.
- "CSS in Depth" by Estelle Weyl — comprehensive CSS reference.
- "Tailwind CSS" documentation — utility-first methodology.
- "Every Layout" — modern layout patterns and philosophy.
- web.dev CSS performance articles — rendering optimization.
- "CSS: The Definitive Guide" by Eric Meyer — the classic reference.
