# Motion rules

A self-contained rulebook for deciding whether to animate, which kind of motion to use, and how to build it well on a site, a page or a video. Marks: BAN: is a hard ban, CHECK: is a verification before delivery. Numbers are starting points; judge by eye, then test at slow speed (2 to 5 times slower) and on a throttled CPU.

## 1. What motion is for
Motion has five jobs. Pick one per animation, and write it down.

1. Feedback: the system heard you (press, hover, submit, toggle). 100 to 200 ms.
2. Orientation: where did it come from, where did it go (drawer from its edge, popover from its trigger, list item from where it was inserted).
3. Continuity: this is the same object in a new state (shared element, layout change, route change that keeps a hero image).
4. Emphasis: look here first (one focal entrance, a changed value, a CTA after the proof).
5. Delight: brand character at a rare, earned moment (first success, finished onboarding, a hero signature).
### The earns-its-place test
An animation stays only if every answer is acceptable.

- CHECK: Job. Can I name which of the five jobs it does in one sentence? "It looks cool" is not a job.
- CHECK: Delete test. If I remove it, does anything become harder to understand or confirm? If not, it is decoration; keep it only if it is delight at a rare moment.
- CHECK: Frequency. How often will one person see it?

| Seen | Decision |
|---|---|
| Hundreds of times a day (keyboard shortcuts, command palette, tab switching by key) | No animation at all |
| Tens of times a day (hover, list navigation, menus) | Near-instant, tiny distance, or color only |
| Occasionally (modals, drawers, toasts, route changes) | Standard motion, 200 to 450 ms |
| Rarely (first run, empty to success, hero entrance) | Can be expressive, 500 ms to 1.2 s |

- CHECK: Cost. Does it delay a task, block input, or hold content hostage? Motion must never gate reading or clicking. Keyboard-initiated actions are never animated.
- CHECK: Off state. With motion off, is every state still readable and every piece of content visible?
- Motion should never be the only signal of a change. Pair it with a resting-state change (color, icon, text).

Budget: 1 signature idea, 2 to 3 deliberate moments, quiet feedback elsewhere. Tool surfaces get feedback and state motion only.

## 2. Taxonomy of web motion
For each kind: use it when, avoid it when, and the build default.
### Micro-interactions and state transitions
- Use: press, hover, focus, toggle, tab indicator, checkbox, accordion, copy confirmation, form validation.
- Avoid: anything that changes layout bounds on hover; hover as the only way to reach an action (touch has no hover).
- Build: CSS transitions on transform, opacity, color. Press: scale 0.97 on :active, 100 to 160 ms. Hover lift 1 to 2px or color shift, 150 to 200 ms. Gate hover motion with `@media (hover: hover) and (pointer: fine)`. Prefer transitions to keyframes for anything that can be triggered rapidly: transitions retarget mid-flight, keyframes restart from zero.
### Entrance and reveal
- Use: content arriving in reading order (hero, a section heading, a grouped list), so the eye is led.
- Avoid: revealing every section the same way; hiding content that search engines or no-JS users need; replaying on scroll back up.
- Build: opacity plus 12 to 24px translate, once, 500 to 800 ms ease-out, via IntersectionObserver or CSS scroll-driven animation. Content is visible in its default markup; JS adds the hidden start state.
### Scroll-triggered versus scroll-linked
- Triggered: crossing a threshold plays a time-based animation once. Cheap and safe. Use for reveals and counters.
- Linked (scrubbed): progress equals scroll position, so it is reversible and the user controls speed. Use for a drawn line, a progress bar, a parallax layer, a before/after. Easing for a scrubbed tween is linear (the scroll is the easing).
### Pinned storytelling and scrubbing
- Use: a product that changes through steps (a feature tour, a process, an exploded view) where each step needs the same screen position.
- Avoid: more than 1 or 2 pinned sections per page; pinning on small screens; pin lengths so long the page feels stuck; anything where scrolling speed is altered.
- Build: GSAP ScrollTrigger (section 4). On mobile and in reduced motion, collapse to a normal stacked layout, not a broken pin.
### Parallax
- Use: depth on background or decorative layers, small delta (5 to 15 percent of height), different speeds per layer, at most 3 layers.
- Avoid: text, controls, and anything the user must read while it drifts; whole pages of parallax.
- BAN: parallax on body copy, on every section, or as the page's only idea.
### Cursor-reactive effects
- Use: one focal spotlight or glow following the pointer, or magnetic pull on one primary CTA (pull factor about 0.3, clamped inside its hit box). Subtle tilt on a single hero object.
- Avoid: touch devices (gate with `(hover: hover) and (pointer: fine)`), more than 1 or 2 focal elements, trails, and decorative cursor replacements.
- BAN: custom mouse cursors and cursor trails with no job.
- Build: write pointer position to CSS variables or a quickTo setter from one pointermove listener; smooth with a spring or quickTo so it has momentum; never store position in component state.
### Page and route transitions (View Transitions API)
- Use: navigation where the user should feel direction or continuity: list to detail (forward), detail to list (back), a persistent hero morphing.
- Avoid: a full-screen wipe on every link; slides on lateral navigation (tab to tab), which falsely implies depth; delays that wait on slow data.
- Build: `document.startViewTransition()` for same-document updates, `@view-transition { navigation: auto }` for multi-page sites. Exit about 150 ms, enter about 210 ms, move 300 to 450 ms. Never block navigation on an animation; cap exit at about 250 ms.
### Shared-element and layout transitions
- Use: a card growing into its detail, a reordered list, a tab underline sliding, an accordion that pushes siblings.
- Avoid: wrapping static content, more than one major shared pair per navigation, text that changes size a lot (raster snapshots look ghosted; for text, show only the new snapshot at full resolution).
- Build: View Transitions with a unique `view-transition-name` per live element, or FLIP (first, last, invert, play) with GSAP Flip, or a layout animation in a React motion library. Do not animate width and height directly.
### Loading and skeleton
- Use: skeletons that match the final layout for known structures; small spinner or progress for unknown waits; optimistic UI for fast actions.
- Timing: under 100 ms show nothing; 100 ms to 1 s a subtle indicator; 1 to 10 s a clear state, with progress if measurable; over 10 s detail plus a way out. Never flash a spinner for waits under about 300 ms.
- Build: shimmer as a background-position sweep, 1.2 to 1.6 s loop, one sweep synchronized per group; fade real content in (do not pop); reserve space so nothing shifts. Stop the loop when offscreen or when content mounts.
### Number counters
- Use: one headline metric, counting once on first view, 800 to 1500 ms, strong ease-out.
- Build: final number already in the markup (and in an accessible label); tabular numerals so width does not jitter; format with Intl.NumberFormat.
### SVG path drawing and morphing
- Use: a route, a signature, a diagram connector, an underline, a chart line; morph for icon-to-icon states (menu to close).
- Build: stroke-dashoffset (CSS, with `pathLength="1"`) or GSAP DrawSVG; MorphSVG for complex shape morphs (check the middle frame, set shapeIndex if it twists). The element needs a visible stroke. Fill cannot be drawn this way.
### Text animation (split, stagger, kinetic type)
- Use: one headline, reveal by line (mask rise) or by word; chars only for short display text (about 8 words or fewer).
- Avoid: body copy, long paragraphs, anything users must read fast, letter-by-letter on every heading.
- Build: SplitText with masks; keep text selectable and a screen-reader label; revert on cleanup; split after fonts load. Stagger 0.015 to 0.03 s per char, 0.05 to 0.08 s per word, 0.08 to 0.12 s per line.
### Marquee and ticker
- Use: a logo or proof strip that is truly continuous, at most one per page; constant speed (linear is correct here), 40 to 80 px per second.
- Build: duplicated track with the copy `aria-hidden`; pause on hover and focus; stop for reduced motion (show a static wrapped row); provide a pause control because it runs longer than 5 seconds.
### Hover effects
- Use: confirm interactivity (1 to 2px lift, underline draw, arrow nudge, image zoom inside a clipped frame), 150 to 200 ms. Avoid: scale that pushes neighbors, hover-only access to essential info. Always give touch and keyboard focus an equivalent.
### Canvas and WebGL ambient motion
- Use: only when the visual is the brand idea (a data globe, a shader surface, 3D product). Poster image first, canvas lazy-loaded.
- Avoid: generic particles, drifting blobs, shader backgrounds behind dense text.
- Build: dynamic import, start on IntersectionObserver, pause offscreen and on `visibilitychange`, cap device pixel ratio near 2, one rAF loop, static fallback on reduced motion and weak devices.
### Lottie and video backgrounds
- Use: authored icon or character animation (small file); a muted product loop that actually shows the product doing something.
- Build: video muted, playsinline, loop, poster set, preload minimal, under about 6 s per loop, a visible pause control, stops for reduced motion and when offscreen. Lottie files kept small and paused offscreen.
### Data-chart animation
- Use: draw-in once on first view (400 to 800 ms ease-out) so the shape of the data lands; smooth value updates (300 to 500 ms) so changes are traceable.
- Build: animate bars with scaleY from a bottom origin, lines with dashoffset or clip-path, not by changing height. Data and labels readable immediately; under reduced motion render the final chart at once.

## 3. Timing and easing
### Durations by type
| Motion | Duration |
|---|---|
| Press, hover, focus ring | 100 to 160 ms |
| Toggle, color, tab indicator, tooltip | 150 to 220 ms |
| Dropdown, menu, popover | 150 to 250 ms |
| Modal, drawer, sheet | 200 to 400 ms (exit 60 to 70 percent of enter) |
| Route or view change | 250 to 450 ms |
| Scroll reveal | 500 to 800 ms, 12 to 24px travel |
| Hero entrance, whole sequence | up to about 1.2 s, never blocking input |
| Stagger step / whole stagger | 30 to 80 ms / total at most 400 to 600 ms |
| Counter, SVG draw | 800 to 1500 ms |
| Skeleton shimmer, ambient loop | 1.2 to 1.6 s per cycle |
| Scrubbed motion | tied to scroll; catch-up lag 0.5 to 1 s |

Scale duration with distance and with rarity: small and frequent is short; big and rare may be long. Product UI stays at 150 to 250 ms. A 180 ms response feels more responsive than 400 ms even if the end state is identical.
### Named easing curves
| Name | cubic-bezier | Feels | Use |
|---|---|---|---|
| ease-out-quart | 0.25, 1, 0.5, 1 | calm, settles softly | default understated arrivals |
| ease-out-quint | 0.22, 1, 0.36, 1 | confident, longer tail | reveals, panels |
| ease-out-expo | 0.16, 1, 0.3, 1 | fast launch, long soft landing | hero entrances, premium feel |
| strong ease-out | 0.23, 1, 0.32, 1 | snappy and responsive | popovers, menus, press release |
| standard | 0.2, 0, 0, 1 | neutral, practical | moving between states |
| ease-in-out strong | 0.77, 0, 0.175, 1 | deliberate travel | on-screen movement, clip reveals |
| ease-in-out expo | 0.87, 0, 0.13, 1 | dramatic, cinematic | big scene changes |
| drawer | 0.32, 0.72, 0, 1 | native, sheet-like | drawers, sheets, route slides |
| accelerate (ease-in) | 0.3, 0, 1, 0.3 | leaves quickly | exits only |
| ease-in-expo | 0.7, 0, 0.84, 0 | gathers then goes | rare dramatic exits |
| back-out | 0.34, 1.56, 0.64, 1 | tiny overshoot, playful | one playful element, not a system |
| linear | none | constant rate | marquee, progress, spinners, scrubbed tweens, brief color or opacity feedback |



GSAP equivalents: power3.out near cubic-out, power4.out near quart-out, expo.out near ease-out-expo, expo.inOut for dramatic travel, "none" for linear. Prefer `autoAlpha` to `opacity` so hidden items stop catching clicks, and timelines with labels over chained `delay`.
- BAN: browser-default `ease` or `ease-in-out` left in place on everything; ease-in on entering UI (it delays the exact moment the user watches); scale from 0 (start at 0.92 to 0.97 with opacity 0).
- Direction: ease-out for entering and responding, ease-in for leaving, ease-in-out for moving between two on-screen positions, linear for constant-rate motion or brief color and opacity feedback. Preserve the platform's native curve for system transitions.
- Use no more than 2 to 3 distinct curves per project. One easing character for the whole product: snappy (150 to 250 ms, expo-out), smooth (300 to 500 ms, cubic or quart out), or springy.
### Springs versus curves
- Curves have a fixed duration and are predictable; use them for most UI, reveals, and anything a designer must hand over as tokens.
- Springs have no fixed duration, keep velocity when interrupted, and suit drag, flick-to-dismiss, follow-the-pointer, and gestures the user may reverse mid-motion. Starting points: stiffness about 100 with damping about 20 (no visible bounce), or duration 0.5 with bounce 0.1 to 0.3. Stiff and well damped is confident; loose is playful.
### Asymmetry
- Enter slower than exit: a card takes 0.4 s to appear and 0.25 s to leave. Exit at 60 to 70 percent of enter.
- Slow where the user is deciding, fast where the system responds (a hold-to-confirm fill is slow on press, instant on release).
### Stagger
- 30 to 80 ms per item, total capped near 500 ms. Stagger only items that appear as a list or group, never every section on the page.
- For long lists, stagger only the first 8 or so visible items; the rest appear together.
### Choreography
- One lead element at a time. The element that moves first reads as most important.
- Arrival order: background, structure, headline, supporting copy, CTA. Overlap entries instead of waiting for each to finish.
- Animate the cause first (the thing the user touched), then the effect.
- Related elements share duration and easing. Travel direction stays logical: forward moves left or up, back moves right or down, and a right-side panel enters from the right.
- A scene has three phases: build (staggered arrival), breathe (settled, at most one ambient motion), resolve (decisive end). Let the finished state sit.

## 4. Implementation
### Choosing the tool (lightest that works)
1. CSS transition: any state change triggered by a class, attribute, :hover, :focus-visible, :active.
2. CSS keyframes: predetermined one-shot or loop with no JS control needed. Runs off the main thread.
3. `@starting-style`: enter transitions from display or DOM insertion without JS.
4. CSS scroll-driven animation (`animation-timeline: view()` or `scroll()`, `animation-range`): reveals, progress bars, simple parallax. Wrap in `@supports (animation-timeline: view())` and keep the content visible otherwise.
5. IntersectionObserver: trigger once when something enters view; pause offscreen work.
6. Web Animations API (`element.animate`): imperative one-offs with CSS-level performance, cancelable and interruptible, no library.
7. View Transitions: route and state changes with shared elements.
8. GSAP (+ ScrollTrigger, SplitText, Flip, DrawSVG, MorphSVG, MotionPath, Observer): timelines with sequencing, pin and scrub, scroll choreography, SVG, text. Every plugin is free and ships in the `gsap` package.
9. A React motion library (Motion, formerly Framer Motion): layout and shared-layout animation, exit animation via `AnimatePresence`, gestures, `useScroll`, `useSpring`, `useReducedMotion`. Its x/y shorthands run on the main thread; for heavy pages use full transform strings, CSS, or WAAPI.
10. Canvas, WebGL, Remotion: only when the idea needs them. Never mix GSAP and a React motion library in one component tree.

### Recipe 1: reveal on scroll (IntersectionObserver, content visible without JS)
```html
<script>document.documentElement.classList.add('js')</script>
```
```css
.js .reveal { opacity: 0; transform: translateY(16px);
  transition: opacity .6s cubic-bezier(.16,1,.3,1), transform .6s cubic-bezier(.16,1,.3,1);
  transition-delay: calc(var(--i, 0) * 70ms); }
.js .reveal.is-in { opacity: 1; transform: none; }
@media (prefers-reduced-motion: reduce) { .js .reveal { transform: none; transition: opacity .2s; transition-delay: 0s; } }
```
```js
const io = new IntersectionObserver((entries, o) => entries.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('is-in'); o.unobserve(e.target); }
}), { rootMargin: '0px 0px -10% 0px' });
document.querySelectorAll('.reveal').forEach(el => { el.style.setProperty('--i', el.dataset.i || 0); io.observe(el); });
```
### Recipe 2: CSS scroll-driven reveal and progress bar
```css
@supports (animation-timeline: view()) {
  .rise { animation: rise linear both; animation-timeline: view(); animation-range: entry 0% entry 60%; }
  @keyframes rise { from { opacity: 0; transform: translateY(24px); } to { opacity: 1; transform: none; } }
  .progress { transform-origin: left; animation: grow linear both; animation-timeline: scroll(root); }
  @keyframes grow { from { transform: scaleX(0); } to { transform: scaleX(1); } }
}
@media (prefers-reduced-motion: reduce) { .rise, .progress { animation: none; } }
```
### Recipe 3: staggered text (SplitText line mask)
```js
gsap.registerPlugin(SplitText);
SplitText.create('.hero h1', { type: 'lines', mask: 'lines', autoSplit: true,
  onSplit: (self) => gsap.from(self.lines, { yPercent: 110, duration: .9, ease: 'expo.out', stagger: .08 }) });
```
`autoSplit` re-splits when fonts load or the width changes; returning the tween from `onSplit` lets it clean up and resync. Use `type: 'words, chars'` only for short display text. Do not use `text-wrap: balance` on split text. Revert on unmount.
### Recipe 4: scroll-scrubbed pinned story (timeline on the trigger, with matchMedia)
```js
gsap.registerPlugin(ScrollTrigger);
const mm = gsap.matchMedia();
mm.add({ wide: '(min-width: 900px)', calm: '(prefers-reduced-motion: no-preference)' }, (ctx) => {
  if (!ctx.conditions.wide || !ctx.conditions.calm) return;      // stacked static layout otherwise
  gsap.timeline({ defaults: { ease: 'none' },
    scrollTrigger: { trigger: '.story', start: 'top top', end: '+=2000', scrub: 1, pin: true } })
    .from('.s1', { autoAlpha: 0, y: 40 })
    .to('.s1', { autoAlpha: 0 }, '+=1')
    .from('.s2', { autoAlpha: 0, y: 40 }, '<');
});
// on unmount: mm.revert()
```
Rules: put ScrollTrigger on the timeline or a top-level tween, never on a child tween; do not animate the pinned element itself, animate its children; scrub or toggleActions, not both; create triggers in page order (or set `refreshPriority`); call `ScrollTrigger.refresh()` after images, fonts or dynamic content change layout; remove `markers` before shipping. Horizontal pan: pin the wrapper, tween the inner track's `x` or `xPercent` with `ease: 'none'`, end distance equals track width minus viewport; for triggers inside it use `containerAnimation` (no pin or snap there). Do not nest ScrollTriggered animations inside a parent timeline.
### Recipe 5: parallax (decorative layers only)
```js
gsap.utils.toArray('[data-speed]').forEach(el => gsap.to(el, {
  yPercent: () => -10 * el.dataset.speed, ease: 'none',
  scrollTrigger: { trigger: el.parentElement, start: 'top bottom', end: 'bottom top', scrub: true } }));
```
Clip the wrapper with `overflow: hidden`; background layers move slowest. Put it inside the same matchMedia gate as Recipe 4.
### Recipe 6: cursor spotlight and magnetic pull
```css
.spot { --mx: 50%; --my: 50%;
  background: radial-gradient(420px circle at var(--mx) var(--my), rgb(255 255 255 / .12), transparent 60%); }
```
```js
if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
  const el = document.querySelector('.spot'); let raf;
  el.addEventListener('pointermove', e => { cancelAnimationFrame(raf); raf = requestAnimationFrame(() => {
    const r = el.getBoundingClientRect();
    el.style.setProperty('--mx', e.clientX - r.left + 'px'); el.style.setProperty('--my', e.clientY - r.top + 'px'); }); });
}
// magnetic CTA: reuse one tween per axis instead of creating tweens per event
const xTo = gsap.quickTo('.cta', 'x', { duration: .4, ease: 'power3' });
const yTo = gsap.quickTo('.cta', 'y', { duration: .4, ease: 'power3' });
// on pointermove over the CTA: xTo((e.clientX - cx) * .3); yTo((e.clientY - cy) * .3);
// on pointerleave: xTo(0); yTo(0);
```
The spotlight repaints a gradient, so keep it to one bounded region. Remove listeners on cleanup.
### Recipe 7: view transition (same-document, with shared element and multi-page opt-in)
```js
function go(update, img) {
  if (!document.startViewTransition || matchMedia('(prefers-reduced-motion: reduce)').matches) return update();
  if (img) img.style.viewTransitionName = 'hero';                 // name must be unique while it exists
  const t = document.startViewTransition(update);
  t.finished.finally(() => { if (img) img.style.viewTransitionName = ''; });
}
```
```css
@view-transition { navigation: auto; }                              /* multi-page sites */
::view-transition-old(root) { animation: 150ms ease-in both fade-out; }
::view-transition-new(root) { animation: 210ms ease-out 150ms both fade-in; }
::view-transition-group(hero) { animation-duration: .4s; animation-timing-function: cubic-bezier(.32,.72,0,1); }
@keyframes fade-in { from { opacity: 0; } }  @keyframes fade-out { to { opacity: 0; } }
@media (prefers-reduced-motion: reduce) {
  ::view-transition-old(*), ::view-transition-new(*), ::view-transition-group(*) { animation-duration: 0s !important; animation-delay: 0s !important; }
}
```
Notes: `view-transition-name: none` is the default and does nothing; a name must be unique among live elements. The overlay can swallow clicks mid-animation; `::view-transition { pointer-events: none; }` passes them through for unnamed content. Disabling the root animation (hide old root, `animation: none` on new root) keeps unnamed content live. Persistent chrome and floating menus need their own unique name with animation off so they do not flicker. In React, `<ViewTransition>` (enter, exit, share, update triggers, only inside `startTransition`, `useDeferredValue` or Suspense) replaces manual calls; set `default="none"` on named items so background updates do not cross-fade.
### Recipe 8: SVG path draw
```html
<path class="draw" pathLength="1" d="M10 80 C 40 10, 65 10, 95 80" fill="none" stroke="currentColor" stroke-width="2"/>
```
```css
.draw { stroke-dasharray: 1; stroke-dashoffset: 1; animation: draw 1.2s cubic-bezier(.65,0,.35,1) forwards; }
@keyframes draw { to { stroke-dashoffset: 0; } }
@media (prefers-reduced-motion: reduce) { .draw { animation: none; stroke-dashoffset: 0; } }
```
Scrubbed: add `animation-timeline: view(); animation-range: entry 10% cover 50%;` with `animation-timing-function: linear`. GSAP: `gsap.registerPlugin(DrawSVGPlugin); gsap.from('#path', { drawSVG: 0, duration: 1 });`, and `gsap.to('#diamond', { morphSVG: '#bolt', duration: 1, ease: 'power2.inOut' })` for a morph (convert circle, rect, line to paths first with `MorphSVGPlugin.convertToPath`).
### Recipe 9: counter
```js
function count(el, to, ms = 1200) {
  const fmt = new Intl.NumberFormat(), t0 = performance.now();
  const step = t => { const p = Math.min((t - t0) / ms, 1);
    el.textContent = fmt.format(Math.round(to * (1 - Math.pow(1 - p, 4))));
    if (p < 1) requestAnimationFrame(step); };
  requestAnimationFrame(step);
}
```
Call once from an IntersectionObserver; set `font-variant-numeric: tabular-nums`; keep the real value in markup or `aria-label`; skip straight to the end under reduced motion.
### Recipe 10: GSAP in React (cleanup is the whole point)
```js
import { useGSAP } from '@gsap/react';
gsap.registerPlugin(useGSAP, ScrollTrigger);
useGSAP((ctx, contextSafe) => {
  gsap.from('.item', { autoAlpha: 0, y: 20, stagger: .08 });
  const onEnter = contextSafe(() => gsap.to('.cta', { scale: 1.03 }));   // handlers created later
  ref.current.addEventListener('mouseenter', onEnter);
  return () => ref.current.removeEventListener('mouseenter', onEnter);
}, { scope: ref });
```
Always pass `scope`; run GSAP only on the client (never during SSR); without the hook use `gsap.context(fn, ref)` and `ctx.revert()` in the effect cleanup. In Vue and Svelte, create in onMounted or onMount and revert in unmount. Register plugins once at the top level.
### Interruptibility and cleanup rules
- Rapid state changes must cancel or replace prior motion and set the final state directly. Never rely on `transitionend` or `animationend` for correctness.
- Clear timers, observers and listeners on unmount. Kill ScrollTriggers of removed views. Use `gsap.matchMedia()` or `gsap.context()` so everything reverts together.

## 5. Performance
- CHECK: Animate transform and opacity (GSAP: x, y, scale, rotation, autoAlpha). BAN: animating width, height, top, left, margin or padding for movement. Use transforms, FLIP, or grid-row tricks.
- Frame budget is about 16 ms at 60 fps (about 8 ms at 120 Hz). Below about 50 fps in testing, simplify.
- Heavier effects (blur, backdrop-filter, clip-path, mask, shadow) are allowed when they serve the idea, on small regions only. Keep blur under about 20px. Put backdrop blur only on fixed or sticky elements, never on scrolling containers. Grain overlays go on fixed, pointer-events-none layers.
- will-change: set it on elements that are about to animate, remove it afterwards. BAN: `will-change` or `force3D` on everything "just in case".
- Avoid layout thrash: read all layout values, then write; never interleave `getBoundingClientRect` reads between writes in a loop. Do not drive many children from one parent CSS variable that changes per frame; set the transform on the element.
- Prefer one stagger tween to many delayed tweens, `quickTo` for pointer followers, and `ScrollTrigger.batch` or one observer to hundreds of triggers. Avoid window scroll listeners and scroll position in React state. Use scroll-driven CSS, ScrollTrigger, an observer, or motion values that bypass render.
- Mobile: fewer pins, smaller travel, no WebGL unless it is the product, cap pixel ratio, drop parallax. Test on a 4x throttled CPU and a mid-range phone viewport.
- Lazy init: dynamic-import GSAP plugins and WebGL on first need or first intersection; do not register what the page does not use. Pause everything offscreen and when the tab is hidden.
- Call `ScrollTrigger.refresh()` only when layout really changed (images, fonts, content), debounced, not on every frame or resize.
- CHECK: No layout shift from animation (CLS under 0.1); animations never delay LCP; hero image is not hidden behind an entrance.

## 6. Accessibility
- CHECK: Provide a reduced-motion path for travel, scale, smooth scrolling, parallax, scroll-linked effects, and loops. Show the final state immediately. A brief color or opacity transition can stay if the state is available immediately and the transition neither moves content nor delays interaction. Keep progress and loading information available.
- Pattern A (CSS, system level): apply motion in the default stylesheet and override inside `@media (prefers-reduced-motion: reduce)`, or put tokens in variables and set durations to near zero there.
```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important;
    transition-duration: .01ms !important; scroll-behavior: auto !important; }
}
```
  Use this as a safety net, then still hand-tune the important cases (a 200 ms opacity fade is fine).
- Pattern B (GSAP): use `gsap.matchMedia()` with a `reduceMotion` condition; skip or set `duration: 0`. `gsap.matchMediaRefresh()` re-runs handlers after a manual toggle.
- Pattern C (JS libraries and timers): `const rm = matchMedia('(prefers-reduced-motion: reduce)')`; read `rm.matches` at start and listen to `rm.addEventListener('change', ...)`. In React motion libraries use `useReducedMotion`.
- Pattern D (media and loops): reduced motion shows the poster or the final frame and stops video, Lottie, marquee, carousels and canvas loops.
- CHECK: Pause, stop or hide control for anything that moves automatically for more than 5 seconds and sits beside other content (marquee, carousel, background video, ticker). Auto-rotating content also stops on focus, on hover, offscreen, and when the tab is hidden.
- CHECK: Nothing flashes more than 3 times per second, and no large high-contrast flashing area.
- CHECK: No motion is required to understand the content or complete a task. Final states are in the DOM, text is real text, and failure of a script leaves everything visible.
- BAN: scroll-jacking, parallax and magnetic effects for reduced-motion users. Use immediate state and focus feedback for keyboard-initiated actions. Avoid movement that shifts the keyboard focus target.
- Split text keeps an accessible label (SplitText `aria: 'auto'` does this). Counters keep the final number in an accessible label. Marquee duplicates are `aria-hidden`.

## 7. Motion for video and decks
### Remotion basics
Every frame is a pure function of the frame number. Drive all values from `useCurrentFrame()` with `interpolate()` and `spring()`. CSS transitions, timers and `Date.now()` do not render deterministically and are out. Use seeded pseudo-random values derived from an index.
```tsx
import { AbsoluteFill, Sequence, interpolate, spring, useCurrentFrame, useVideoConfig } from 'remotion';
export const Title = () => {
  const frame = useCurrentFrame(), { fps } = useVideoConfig();
  const rise = spring({ frame: frame - 6, fps, config: { damping: 18 } });
  const opacity = interpolate(frame, [6, 20], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  return <AbsoluteFill style={{ justifyContent: 'center', alignItems: 'center' }}>
    <h1 style={{ opacity, transform: `translateY(${(1 - rise) * 40}px)` }}>Headline</h1></AbsoluteFill>;
};
export const Promo = () => <><Sequence from={0} durationInFrames={90}><Title /></Sequence></>;
// <Composition id="Promo" component={Promo} durationInFrames={450} fps={30} width={1920} height={1080} />
```
Scaffold with `npx create-video@latest`, preview with the Studio, render with `npx remotion render <id> out/video.mp4`; a short loop can go through `@remotion/gif`. Always clamp `interpolate`. Use 30 fps by default, 60 for fast UI motion; design at 1920x1080, or 1080x1920 for vertical. Reuse the brand's real tokens (type, color, radius, easing character).
### Pacing
- Default one notch slower than feels natural; first drafts are almost always too fast. Key facts need a hold of at least 1 s (brand mark, key number). End a batch entrance with about 0.5 s of stillness.
- Opening: one hero subject and one complete arc (focus, push in, settle, rest) of at least 3 s, not a crowd.
- Simulated interaction (typing, filtering, clicking) runs at human speed so a viewer could follow along.
- Speed comes from acceleration, not constant velocity. Constant-speed flying reads as cheap. Batches can accelerate through the sequence.
- Cut on action: cut while a cursor or panel is already moving, not after everything has settled. Show the outcome before the mechanism. Narration and on-screen action happen together, not one after the other.
- With beat-driven music: land cuts and accents on beats, but keep whole-frame impacts (screen pulses, shakes, flashes) to about 3 in a piece; everything else moves element layers only. Ship a version with and without the music bed.
### Text and captions
- Captions at least about 5 percent of frame height (about 56 px at 1080p); supporting text at least about 3 percent. Check on a phone-size preview. Text is either obviously texture (blurred, dimmed) or truly readable, never in between.
- Keep a title on screen long enough to read it twice. Use masks and line rises for titles, quick fades for captions.
### Transitions between scenes
- A transition states a relationship: crossfade means it continues, hard cut means disruption or a register change, slow dissolve means drift, push means next point, zoom-through means escalation. Do not crossfade everything.
- Pick one primary transition for about 60 to 70 percent of cuts and one or two accents. Save the boldest for the climax; end with the slowest and simplest.
- Duration by energy: calm 0.5 to 0.8 s, medium 0.3 to 0.5 s, high 0.15 to 0.3 s. Slide changes in a deck stay under about 400 ms.
- In a multi-scene piece, let the transition do the exiting: do not animate content out and then also transition. Only the final scene fades out.

One idea per slide, one primary slide transition or none, and vary layout and density for pacing.

## 8. Anti-slop motion
BAN: the same fade-up on every section with an identical duration and ease.
BAN: infinite floating or drifting blobs, orbs and gradient meshes as the "alive" layer.
BAN: bounce or overshoot on everything. One playful element may overshoot; the system does not.
BAN: glow pulse, breathing buttons, shimmering badges, looping arrows that bounce forever.
BAN: parallax on everything, or on text.
BAN: scroll-jacking (hijacked wheel speed, forced snapping that fights the scroll, scroll-locked intros).
BAN: cursor trails and custom cursors, typewriter on every heading, confetti with no event behind it.
BAN: animations that replay every time the user scrolls up and down.
BAN: preloaders and intro screens that make a returning user wait. Intros are skippable, never repeat within a session.
BAN: motion half built. If the page claims motion it must actually move; if not shippable in scope, ship a clean static page.
### Choosing one signature motion idea tied to the business
1. Name what the business actually does in one verb (settle, route, assemble, reveal, stream, grow, connect).
2. Find the physical or behavioral analogue of that verb in its product.
3. Make that the one repeated move, with one duration and one easing character, used 3 to 5 times across the experience (hero, a section, a hover, the loading state, the success state).
4. Everything else stays quiet: fades and feedback in the same easing.

| Business | Signature idea | Built with |
|---|---|---|
| Fintech, accounting | Numbers settle: counters and a ledger line that resolves | counter, tabular numerals, ease-out-quart |
| Logistics, travel | A route draws and a marker travels it | SVG draw, MotionPath, scrubbed on scroll |
| Developer tool | Code types, resolves to a result, then the UI answers | text stepper, clip reveal, no bounce |
| Editorial, publishing | Line masks rise like a page being set | SplitText line mask, slow ease-out-expo |
| Hardware, product | The object turns as the story scrolls | pinned scrub, canvas or image sequence |
| Wellness, hospitality | Slow dissolves and image crossfades, almost no travel | opacity, blur crossfade, long durations |
| Law, healthcare, government | Almost none: clear feedback and orientation only | state transitions, view transitions |
| AI product | Output arrives as it is produced (streamed text, progressive render) | text reveal tied to real data |

Test: replace the brand name and the idea should stop making sense. If it would fit any site, it is a template.

## 9. Motion pre-flight checklist (20)
1. CHECK: Every animation has a named job (feedback, orientation, continuity, emphasis, delight).
2. CHECK: Passes the delete test, or is delight at a rare moment.
3. CHECK: Frequency decided: use immediate state feedback for keyboard-driven or repeated actions.
4. CHECK: One signature idea, repeated consistently; no more than 2 to 3 curves in the project.
5. CHECK: Durations come from the table; exits are 60 to 70 percent of enters; product UI stays at 150 to 250 ms.
6. CHECK: Keep native system curves. For custom travel, use ease-out on entry and ease-in or faster ease-out on exit. Use linear for constant-rate motion or brief color and opacity feedback.
7. CHECK: Stagger is 30 to 80 ms, total under about 500 ms, and only for list-like groups.
8. CHECK: One lead element per moment; arrival order follows hierarchy.
9. CHECK: Only transform and opacity (plus small bounded filter, clip-path, mask effects); no layout properties animated.
10. CHECK: will-change used only on elements about to animate; no layout thrash; no per-frame state in React.
11. CHECK: Content is visible with no JS and with motion off; hidden start states are applied by script.
12. CHECK: Check the page with reduced motion enabled. Travel, smooth scrolling, parallax, scrub, loops, and decorative video stop. The final state stays usable.
13. CHECK: Anything auto-moving over 5 seconds has a pause control and stops offscreen, on focus and on hidden tabs.
14. CHECK: Nothing flashes more than 3 times per second.
15. CHECK: Scroll effects use scroll-driven CSS, an observer or ScrollTrigger; no window scroll listeners; at most 1 or 2 pins; refresh after layout changes.
16. CHECK: Hover and cursor effects gated to hover-capable pointers, with a touch equivalent.
17. CHECK: Cleanup verified: observers, listeners, timers, tweens, ScrollTriggers and canvas loops are killed on unmount and route change.
18. CHECK: Interrupting works: rapid clicks, reverse scroll, mid-drag release leave a correct final state.
19. CHECK: Tested at 4x CPU throttle and on a phone viewport; about 60 fps; no CLS from motion; LCP not delayed.
20. CHECK: Recorded or captured at 0, 25, 50, 100 percent and slowed 2 to 5 times; start and end states are right; markers and dev tools removed. If it could not be run, say so.

## 10. Motion brief (fill before building)
```
Product and audience:
Surface: marketing page / product UI / video / deck
Motion level (1 static to 10 cinematic) and why:
Character: snappy / smooth / springy   Easing used (max 3):
Signature idea (one verb, tied to the business):
Where it appears (3 to 5 places):
Deliberate moments (max 3): hero / proof point / CTA, each with its job:
Feedback layer (press, hover, focus, toggle, loading, success):
Scroll plan: none / reveals only / one scrubbed section / one pin   Why:
Route transitions: none / fade / directional / shared element   Pair:
Tools: CSS / scroll-driven CSS / IntersectionObserver / WAAPI / View Transitions / GSAP / React motion library / Remotion
Duration set (feedback / UI / large / hero):
Reduced-motion version of each moment:
Pause controls needed (anything over 5 s):
What stays still on purpose:
Performance plan (mobile cuts, lazy init, offscreen pause):
Verification: frames captured at 0, 25, 50, 100 percent; throttle run; interruption test
```

---
Receipt code: granite-5902
(Copy this exact code into DESIGN_RECEIPT.md next to this file's name. It proves the file was read to the end.)
