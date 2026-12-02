---
id: hci-03
title: "Interaction Design and UX/UI Principles"
domain: human_computer_interaction
subdomain: interaction_design
abstract: "Interaction design creates engaging, effective user experiences through research, ideation, prototyping, and testing. This treatise covers design thinking methodology, UX/UI design principles, information architecture, visual design, interaction patterns, design systems, user research methods, and the iterative design process that shapes modern digital products."
keywords: [interaction design, UX design, UI design, design thinking, user research, prototyping, design systems, usability, information architecture]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Norman Design of Everyday Things, Krug Don't Make Me Think, Cooper About Face, Garrett Elements of User Experience, Nielsen Usability Engineering]
evidence_class: widely_accepted_practice
related: [hci-01, hci-04, hci-06]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/32_HUMAN_COMPUTER_INTERACTION/03_interaction_design.md
document_type: document
last_reviewed: 2026-11-25
---

# Interaction Design and UX/UI Principles

## 1. Interaction Design Overview

Interaction design (IxD) creates engaging, effective user experiences — the discipline of designing how users interact with digital products. It encompasses: user research (understand needs), ideation (generate solutions), prototyping (test ideas), and iteration (refine based on feedback).

UX (user experience) = overall experience; UI (user interface) = visual/interactive elements. UX is broader — includes research, strategy, content; UI is the visual implementation.

## 2. Design Thinking Process

### 2.1 Empathize

Understand users through research:

- **User interviews**: understand needs, pain points, contexts.
- **Observation**: watch users in natural contexts.
- **Surveys**: quantitative data on preferences, behaviors.
- **Personas**: synthesize research into representative user profiles.

### 2.2 Define

Synthesize findings into problem statements:

- **Problem framing**: 'How might we...?' questions.
- **User needs**: what users need to accomplish.
- **Success criteria**: how to measure success.

### 2.3 Ideate

Generate solution ideas:

- **Brainstorming**: divergent thinking — many ideas.
- **Sketching**: quick visual exploration.
- **Storyboarding**: narrative scenarios.
- **Mind mapping**: explore relationships.

### 2.4 Prototype

Build testable representations:

- **Low-fidelity**: paper sketches, wireframes — fast, cheap.
- **Mid-fidelity**: digital wireframes, clickable prototypes — test interactions.
- **High-fidelity**: interactive prototypes with real content — test visual design.

### 2.5 Test

Evaluate with users:

- **Usability testing**: observe users performing tasks.
- **A/B testing**: compare variants.
- **Surveys**: collect feedback.
- **Analytics**: usage data.

Iterate based on findings — design is iterative, not linear.

## 3. UX/UI Design Principles

### 3.1 User-centered design

Design for users, not for designers:

- **User needs first**: solve user problems, not technical problems.
- **User research**: base decisions on evidence, not assumptions.
- **User testing**: validate with real users.

### 3.2 Simplicity

- **Don't make me think** (Krug): users should instantly understand.
- **Progressive disclosure**: show essential first, details on demand.
- **Visual hierarchy**: emphasize important elements.
- **Whitespace**: use space to organize, reduce clutter.

### 3.3 Consistency

- **Internal consistency**: same patterns within product.
- **External consistency**: match platform conventions.
- **Design systems**: reusable components ensuring consistency.

### 3.4 Feedback

- **Immediate acknowledgment**: respond to actions instantly.
- **Progress indication**: show progress for long operations.
- **Error prevention**: prevent errors before they happen.
- **Error recovery**: clear error messages, easy recovery.

### 3.5 Affordances and signifiers

- **Affordances**: what actions are possible.
- **Signifiers**: cues indicating affordances.
- **Design**: make actions obvious — users shouldn't guess.

### 3.6 Accessibility

- **Perceivable**: information perceivable by all — alt text, captions.
- **Operable**: all functionality operable — keyboard navigation, voice control.
- **Understandable**: information understandable — clear language, predictable behavior.
- **Robust**: works with assistive technologies — screen readers, switch access.

## 4. Information Architecture (IA)

Organize and structure information:

- **Organization schemes**: how to group content — by topic, task, audience, time.
- **Organization structures**: how to relate content — hierarchy, database, hypertext.
- **Labeling systems**: names for categories, navigation — clear, consistent terminology.
- **Navigation systems**: how users move through information — menus, breadcrumbs, search.
- **Search systems**: find information — search algorithms, filters, faceted navigation.

Good IA: users find information quickly, understand where they are, know where to go.

## 5. Visual Design

### 5.1 Typography

- **Font selection**: readability, personality — sans-serif for UI, serif for reading.
- **Hierarchy**: size, weight, color for emphasis.
- **Readability**: line length, spacing, contrast — WCAG guidelines.

### 5.2 Color

- **Color theory**: hue, saturation, value — color relationships.
- **Semantic color**: red = error/danger, green = success, blue = info/link.
- **Accessibility**: sufficient contrast (WCAG AA: 4.5:1, AAA: 7:1).
- **Cultural differences**: color meanings vary — red = luck in China, danger in West.

### 5.3 Layout

- **Grid systems**: organize content — 8pt grid, column grids.
- **Visual hierarchy**: size, position, color, whitespace.
- **Whitespace**: breathing room — improves readability, reduces clutter.
- **Responsive design**: adapt to screen sizes — mobile, tablet, desktop.

### 5.4 Iconography

- **Icon design**: recognizable, consistent style.
- **Icon + label**: icons alone ambiguous — pair with text for clarity.
- **Cultural differences**: icon meanings vary — test across cultures.

## 6. Interaction Patterns

Common UI patterns:

- **Navigation**: menus, tabs, breadcrumbs, pagination.
- **Forms**: input fields, validation, submission.
- **Feedback**: loading states, success/error messages, notifications.
- **Overlays**: modals, dialogs, popovers, tooltips.
- **Data display**: tables, lists, cards, dashboards.
- **Media**: image galleries, video players, audio controls.
- **Search**: search boxes, filters, faceted navigation.

Pattern libraries: Material Design, Apple HIG, Microsoft Fluent — platform conventions.

## 7. Design Systems

Reusable components ensuring consistency:

- **Component library**: buttons, inputs, cards — consistent implementation.
- **Design tokens**: colors, spacing, typography — single source of truth.
- **Documentation**: usage guidelines, examples — ensure correct use.
- **Benefits**: consistency, efficiency, scalability — team alignment.

Examples: Material Design (Google), Human Interface Guidelines (Apple), Fluent (Microsoft), Polaris (Shopify).

## 8. User Research Methods

### 8.1 Qualitative research

- **Interviews**: understand needs, motivations — open-ended.
- **Usability testing**: observe task performance — identify issues.
- **Contextual inquiry**: observe users in natural context.
- **Diary studies**: users log experiences over time.

### 8.2 Quantitative research

- **Surveys**: large-scale preferences, behaviors — SUS, UMUX, custom.
- **Analytics**: usage data — funnels, drop-off, engagement.
- **A/B testing**: compare variants — statistical significance.

### 8.3 Mixed methods

Combine qualitative + quantitative — triangulate findings.

## 9. Prototyping and Iteration

- **Low-fidelity**: paper sketches, wireframes — fast, cheap, test concepts.
- **Mid-fidelity**: digital wireframes, clickable prototypes — test interactions.
- **High-fidelity**: interactive prototypes — test visual design, content.
- **Tools**: Figma, Sketch, Adobe XD, InVision — collaborative prototyping.

Iteration: design → prototype → test → refine — repeat until validated.

## 10. Challenges and Open Problems

- **AI integration**: design for AI systems — transparency, control, trust.
- **Cross-device**: seamless experience across devices — synchronization, continuity.
- **Accessibility at scale**: inclusive design for all — aging population, disabilities.
- **Ethical design**: dark patterns, persuasive technology, privacy — responsible design.
- **Measurement**: measuring UX quality — subjective, context-dependent.
- **Globalization**: design for cultural diversity — localization, internationalization.

## 11. Summary

Interaction design creates engaging user experiences through design thinking (empathize → define → ideate → prototype → test), UX/UI principles (user-centered, simplicity, consistency, feedback, accessibility), information architecture (organization, navigation, search), visual design (typography, color, layout), interaction patterns, and design systems. User research methods (qualitative + quantitative) inform design decisions. Iterative prototyping and testing validate designs. Modern challenges include AI integration, cross-device consistency, accessibility, and ethical design — designing technology that truly serves users.

## 12. The Five Planes of User Experience

Jesse James Garrett's framework in *The Elements of User Experience* decomposes UX design into five dependency-ordered planes:

1. **Strategy plane** — what the product is for and who it serves: user needs, business goals, product objectives. Failure here means building the wrong thing beautifully.
2. **Scope plane** — what the product will and won't do: functional specifications and content requirements. Defines boundaries before design begins.
3. **Structure plane** — how the product is organized: interaction design (how users accomplish tasks) and information architecture (how content is structured).
4. **Skeleton plane** — how the product is laid out: interface design (arrangement of interface elements) and navigation design (how users move through it).
5. **Surface plane** — what the product looks like: visual design — typography, color, imagery.

The dependency ordering matters: a beautiful surface (plane 5) cannot rescue a broken strategy (plane 1). Teams that skip planes — jumping from stakeholder request straight to visual mockups — produce pretty interfaces for the wrong problems. Conversely, spending months on strategy before any sketching produces analysis paralysis. The practical balance: validate assumptions at the lowest plane where they can be tested cheaply.

## 13. Design Artifacts and Their Purposes

Each artifact communicates a different aspect of the design to different audiences:

| Artifact | Plane | Audience | Fidelity |
|----------|-------|----------|----------|
| User research report | Strategy | Team, stakeholders | N/A (evidence) |
| Personas, scenarios | Strategy/Scope | Team | Narrative |
| Feature list, content inventory | Scope | PM, engineering | Spec |
| Sitemap, user flows | Structure | UX, engineering | Diagram |
| Wireframes | Skeleton | Design, engineering | Low-fi |
| Interactive prototype | Skeleton/Surface | Users (testing), stakeholders | Mid/high-fi |
| Visual mockups, design specs | Surface | Engineering, QA | High-fi |

**Personas** synthesize research into archetypal users — a persona is only as good as its grounding in observed behavior; invented personas become fiction. **Journey maps** plot a user's emotional and behavioral arc across touchpoints over time, revealing pain points that feature-level analysis misses. **Storyboards** narrate a scenario frame-by-frame, making context and motivation visible — especially useful for novel interaction concepts.

## 14. Nielsen's Ten Heuristics in Detail

Jakob Nielsen's heuristics remain the most widely used inspection method. Each deserves concrete interpretation:

1. **Visibility of system status** — every action needs acknowledgment within ~0.1 s (perceived instantaneous response); progress for longer operations; clear state indicators.
2. **Match between system and real world** — use user vocabulary, not system jargon; follow real-world conventions (trash can, inbox).
3. **User control and freedom** — emergency exits everywhere: undo, cancel, back. Users should never feel trapped.
4. **Consistency and standards** — internal consistency (same action → same result) plus external consistency (platform conventions).
5. **Error prevention** — better than good error messages: constraints, confirmations for destructive actions, sensible defaults.
6. **Recognition rather than recall** — make objects, actions, and options visible; minimize memory burden.
7. **Flexibility and efficiency of use** — accelerators (shortcuts, macros) for experts that don't impede novices.
8. **Aesthetic and minimalist design** — every element should earn its place; irrelevant information competes with relevant information.
9. **Help users recognize, diagnose, and recover from errors** — plain-language error messages stating the problem and suggesting a fix, not error codes.
10. **Help and documentation** — help should be searchable, task-focused, and concise; ideally unnecessary through good design.

A heuristic evaluation is typically conducted by 3–5 evaluators independently; findings are aggregated and rated by severity (0 = cosmetic, 4 = catastrophic usability problem).

## 15. Prototyping Fidelity: When to Use What

| Fidelity | Medium | Best for | Cost |
|----------|--------|----------|------|
| Low | Paper sketches, Balsamiq wireframes | Concept validation, layout, information hierarchy | Minutes–hours |
| Mid | Figma click-throughs, InVision | Interaction flows, navigation testing | Hours–days |
| High | Coded prototypes, Figma with real data | Visual design, micro-interactions, user testing realism | Days–weeks |

Rule of thumb: **prototype at the lowest fidelity that can answer the current question**. To test whether users understand the navigation structure, paper wireframes suffice. To test whether a drag gesture feels right, you need something with real timing and touch physics — a paper prototype cannot answer that. High-fidelity prototypes used too early anchor stakeholders on visual details and suppress feedback on structure.

The "Wizard of Oz" technique deserves mention: a human operator simulates system intelligence behind the scenes while users interact with a realistic interface. It is invaluable for testing AI-driven interactions (e.g., a chatbot whose "intelligence" is actually a person) before the AI exists.

## 16. Worked Example: Redesigning a Checkout Flow

Consider an e-commerce checkout with a 68% abandonment rate. Applying the design process:

1. **Empathize**: session recordings show users abandoning at the shipping-cost reveal (step 3 of 5). Interviews reveal surprise at costs and confusion about account creation.
2. **Define**: "How might we let users see total cost early and check out without creating an account?"
3. **Ideate**: (a) single-page checkout with inline cost summary; (b) guest checkout default; (c) progress indicator showing remaining steps.
4. **Prototype**: low-fi wireframe of single-page checkout tested with 5 users — all completed without assistance.
5. **Test & iterate**: measure completion rate, time, errors. Deploy A/B test; single-page variant lifts completion ~12 percentage points (illustrative — real results depend on context).

Notice the sequence: the problem was defined by *data + research*, not assumption; the solution was tested at *low fidelity first*; and success was *measured quantitatively after launch*. This is the canonical loop.

## 17. Exercises

1. **Five planes exercise.** For a fitness-tracking app, write one sentence for each of Garrett's five planes. Which plane would you validate first, and how?
2. **Heuristic audit.** Pick one app and evaluate it against Nielsen's heuristics 1, 3, and 5. Cite specific UI elements as evidence.
3. **Fidelity decision.** Your team wants to test whether users can find the "export data" feature. Which fidelity is appropriate, and what would a paper prototype fail to tell you?
4. **Wizard of Oz design.** Design a Wizard-of-Oz study for a voice-controlled smart-home interface that doesn't exist yet. What does the operator need to see and do?
5. **Artifact mapping.** For each of these stakeholders — engineering lead, CEO, end user in usability test — which artifact best communicates design intent, and why?

## 18. Design Systems in Practice

A design system is more than a component library — it is a shared language aligning product, design, and engineering:

- **Design tokens** — named values for color, spacing, typography, elevation. Tokens create a single source of truth: change `color.brand.primary` once and every platform updates. Tokens also enable theming (light/dark mode, white-label variants).
- **Component library** — reusable UI components (button, input, modal, card) with consistent behavior, states (default, hover, focus, disabled, loading, error), and accessibility built in.
- **Pattern documentation** — guidelines for *when* and *how* to use components: which button variant for which action, when to use a modal vs. a page, form validation timing.
- **Governance** — who can add components, deprecation policy, version management, contribution model.

**Benefits**: consistency across products and teams; faster development (build vs. design from scratch); built-in accessibility (components tested once); easier onboarding (new designers/engineers learn the system, not every product). **Costs**: upfront investment; risk of rigidity (system constraints vs. novel needs); governance overhead.

Examples in the wild: Material Design (Google), Human Interface Guidelines + SF Symbols (Apple), Fluent 2 (Microsoft), Polaris (Shopify), Lightning (Salesforce), Atlassian Design System, GOV.UK Design System.

## 19. Content Design and Microcopy

Interface text — labels, buttons, error messages, empty states, tooltips — is design, not decoration:

- **Voice and tone** — voice is the brand's personality (consistent); tone adapts to context (a checkout error is different from a celebration message).
- **Button labels** — verb + noun describing the outcome: "Save changes" not "Submit"; "Delete 3 files" not "OK". Labels should predict the result of clicking.
- **Error messages** — state what happened, why, and how to fix it: "Password must be at least 8 characters" not "Invalid input." Never blame the user.
- **Empty states** — explain what will appear here and how to get started: "No projects yet. Create your first project to begin."
- **Confirmation dialogs** — only for irreversible actions; state the consequence specifically: "Delete 'Q3 Report'? This cannot be undone."
- **Instructions** — show, don't tell: interactive tours and inline hints beat wall-of-text documentation.

Microcopy affects usability directly: ambiguous labels cause errors; clear error messages reduce support load; good empty states improve activation.

## 20. Design Critique Framework

A structured design critique evaluates work against explicit criteria rather than taste:

1. **Usability**: Can users accomplish their goals? Are there visible usability problems (violations of Nielsen's heuristics)?
2. **Consistency**: Does this match the design system and platform conventions? Are patterns used correctly?
3. **Accessibility**: Are WCAG basics met — contrast, keyboard access, labels, focus states?
4. **Content quality**: Is the copy clear, concise, and appropriate for the context? Are labels and error messages helpful?
5. **Visual hierarchy**: Is the most important element most prominent? Does the eye flow logically?
6. **Edge cases**: What happens with empty states, errors, loading, very long content, extreme data?
7. **Feasibility**: Can engineering implement this within constraints? Are interactions technically sound?

Critique rules: critique the work, not the person; be specific (cite elements, not vague impressions); offer alternatives, not just problems; distinguish blockers from suggestions. The goal is improving the design, not winning an argument.

## 21. Research Ops and Design Ops

As design teams scale, process matters:

- **Research repository**: a searchable archive of research findings, tagged by topic and product area — prevents repeated studies and preserves institutional knowledge.
- **Research ops**: standardizing recruitment, consent, incentives, and session logistics so researchers spend time on insight, not administration.
- **Design ops**: maintaining the design system, component libraries, and contribution workflows so design scales without chaos.
- **Critique cadence**: regular structured critiques (weekly or biweekly) where designers present work-in-progress for structured feedback — catches problems before polish makes them expensive to change.
- **Decision records**: documenting why design decisions were made — prevents relitigating settled questions and helps onboard new team members.

## 22. Inclusive and Ethical Design Practice

Design decisions have consequences beyond usability:

- **Dark patterns** — interfaces designed to trick users: disguised ads, forced continuity (hard-to-cancel subscriptions), confirmshaming ("No thanks, I don't want to save money"), roach motel (easy in, hard out). Ethical design explicitly avoids these; some are legally regulated (EU's Digital Services Act, FTC enforcement).
- **Persuasive technology** — variable rewards, streaks, infinite scroll exploit psychological vulnerabilities. Ethical designers ask: does this feature serve the user's goals or the company's metrics?
- **Privacy by design** — collect only what's needed, make data practices transparent, give users control. Privacy is a usability concern: confusing privacy settings are a design failure.
- **Inclusive representation** — imagery, examples, and language should reflect diverse users; default avatars, stock photos, and sample data shouldn't assume a narrow demographic.

The designer's responsibility extends beyond "make it usable" to "make it fair" — the interface shapes behavior, and shaped behavior has real-world consequences.

## 23. Further Reading

- Jesse James Garrett, *The Elements of User Experience* — the five-plane framework.
- Steve Krug, *Don't Make Me Think* — practical, opinionated usability guidance.
- Alan Cooper et al., *About Face* — goal-directed design, personas, scenarios.
- Don Norman, *The Design of Everyday Things* — conceptual models and affordances.
- Nielsen Norman Group articles on heuristics, prototyping, and research methods — freely available and continually updated.
