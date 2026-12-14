# App UX and motion rules

Rules for any screen that people touch: mobile apps, web apps, dashboards, forms, onboarding,
sheets, loaders, buttons and micro-interactions. They come from a review of about twenty short
public design tutorials plus the standard laws of UX, restated in original words and filtered
to the mistakes generated interfaces make most often. BAN means never ship it without a written
reason. CHECK means run the test on the built screen. Numbers are starting points; where a
platform guideline says otherwise, the platform wins.

## 1. Buttons and choices

1. BAN: two buttons of equal weight side by side when one is the main action. One solid, one
   outline or text. One filled primary per screen.
2. BAN: generic labels (Submit, OK, Yes, No, Done) where a verb phrase fits. The label says what
   happens: Create account, Save draft, Discard draft, Post privately.
3. CHECK: size for a thumb. Primary buttons 48 pt (px) tall or more; any tappable icon at least
   44 pt with a hit area larger than the glyph.
4. CHECK: every button has a normal, pressed, and keyboard focus state where supported.
   If the action waits on an asynchronous result, show progress without losing the label or
   shifting layout. If the action can be unavailable, explain how it becomes available.
5. CHECK: a pair of choices has at least 16 pt between them, and the destructive one is not where
   the thumb naturally lands. Destructive and irreversible actions ask once or offer Undo; the
   worst ones use hold to confirm.
6. CHECK: put the main action where the thumb is (bottom half), pinned above the keyboard on forms.

## 2. Forms and fields

7. BAN: a calendar picker for a date far from today (birthdays). Use a number pad and echo the
   result (an age) so a wrong year stands out. Better: do not ask for it.
8. BAN: tiny radio buttons on touch. Use a segmented control or toggle.
9. BAN: removing the label to save space. Put the label inside the field and lift it when typing.
10. CHECK: reward early, punish late. Show success the moment it is true; show errors after blur or
    a short pause, under the field, in plain words, never in a bubble that vanishes.
11. CHECK: validate what can be known early inline (taken username, wrong domain, a phone number in
    a bio). Cut confirm fields and red rule lists where a rule can be enforced silently.
12. CHECK: field text at least 16 pt. Codes are grouped (3-3, 4-4) and monospace so masking does not
    shift characters.
13. CHECK: accept messy input (case, spaces, plus tags) and return clean output; canonicalise
    identifiers server-side.

## 3. Loading, empty and unavailable states

14. BAN: a skeleton whose shape differs from the real content. Draw the same blocks, then fade the
    content in so nothing moves. Test it: skeleton frame equals loaded frame within 1 pt.
15. CHECK: show the shape of the screen within about 0.1 s, fill in section by section top first, load
    the heavy image or video last, after the text is readable. A blank screen feels broken.
16. CHECK: respond to a tap within 400 ms with a pressed state or a skeleton; never a silent wait.
17. BAN: a bare "Unavailable", "Out of stock" or padlock. Every unavailable thing says why, says when
    or how it becomes available (or that it never will) and offers the nearest alternative.
18. CHECK: the last item disappearing transitions into the empty state; it does not jump.

## 4. Scrolling and navigation

19. BAN: a scroll area nested inside a scroll area of the same axis. Only one thing scrolls at a time.
20. CHECK: at the end of an inner scroll, hand off to the outer page or dismiss the sheet by pulling down
    at the top. Add a soft edge fade where more content exists.
21. BAN: auto-advancing carousels, banners and tips. People read moving content as an ad. Use one clear
    hero and sliders the user moves (swipe, tap Next).
22. CHECK: tab order and lists use serial position: key actions at the ends, the most common choice first.

## 5. Sliders and numeric input

23. CHECK: a slider shows its value in a bubble above the thumb while dragging, snaps to sensible steps
    with tick marks, and has minus and plus buttons for the last digit. Add a light haptic on snap and
    accessibility increment and decrement.
24. CHECK: when several sliders share a total (time split), the total is preserved automatically and
    each slider is labelled with what it controls.

## 6. Dark mode and tokens

25. BAN: inverting a light design. No pure black backgrounds (use a tinted dark base) unless the screen
    is meant to look off. No glowing shadows; show elevation with lighter surfaces.
26. CHECK: titles off-white, secondary text grey; desaturate brand colours in dark so they stop vibrating;
    contrast at least 4.5:1 for body text and 3:1 for large text and icons in BOTH modes, computed from
    the tokens by a test, not by eye.
27. CHECK: everything comes from one token file; light and dark are two maps of the same names.

## 7. Shape, icons and alignment

28. BAN: default circular-arc rounded corners where a continuous (superellipse) corner is available.
    SwiftUI: RoundedRectangle(cornerRadius:style: .continuous). Route every rounded shape through one helper.
29. CHECK: optical alignment. Align by eye as well as by pixels: a download icon looks low, so nudge it up;
    a play triangle looks left-heavy, so nudge it right; an arrow icon has blank space in its box, so use
    less padding on that side. Keep the offsets in one table and check at 3x.

## 8. Motion

30. CHECK: UI transitions run under 300 ms (a 180 ms select feels faster than a 400 ms one). Longer is
    for rare moments only (reward, launch) and is skippable.
31. CHECK: use the native curve for system transitions. For custom travel, ease out on entry, ease in or use a faster ease-out on exit, and ease in and out between positions. Use linear timing when brief color or opacity feedback, scrubbing, or constant speed calls for it.
32. BAN: an entrance that starts at scale 0 or from nowhere. Start near full size (0.95) with opacity 0.
33. CHECK: press feedback is immediate. A subtle scale can suit a touch control when motion is enabled.
    For keyboard input or reduced motion, use a visible fill, border, or other static state change.
    Anchor popovers to the invoking control and preserve focus behavior.
34. CHECK: things used all day (tab bar, like, record) barely animate; rare moments get the full show.
35. CHECK: groups of items stagger (about 70 ms each) instead of animating as one block; swapping an element
    happens in place; crossfades that still look off get about 2 pt of blur.
36. CHECK: use weight or follow-through only when motion explains an object, gesture, or transition.
    For ordinary controls, use the shortest feedback that makes the state clear.
37. CHECK: state changes expose the final number immediately. If an optional odometer animation
    helps a rare milestone, keep it out of routine comparisons and suppress it in reduced motion.
38. CHECK: one thing gets the spotlight at a time; one idle loop per screen; a Reduce Motion version of every
    animation; no flashes faster than 3 per second.
39. CHECK: tooltips and walkthrough bubbles: once one is open, the next appears without delay or animation.

## 9. Ethics and trust (anything used by minors or with rewards)

40. BAN: fake progress (a bar that starts at 20 percent), fake loading screens, countdowns to loss, streak
    shaming, hidden progress or loss framing. Goal-gradient and unfinished-task effects may inform, never pressure.
41. BAN: inferring emotion or behaviour from movement, taps or cursor to adapt or target a minor. Use choices the
    person makes; collect only aggregate counts.
42. BAN: trusting the client for anything with value (XP, coins, entitlements, roles, rank, time). The app asks
    the server; the server decides. Hiding a control is not protection. Make claims idempotent, use server time,
    canonicalise identities, expire invite codes and links, and re-check access on every request.
43. CHECK: defaults are kind and private (smallest audience, notifications off until asked, optional features off).
44. CHECK: end flows on a calm peak, never on an error, upsell or nag.

## 10. Process

45. CHECK: for each screen, write why each element exists (keep or remove), which laws of UX it relies on (for
    example Hick, Fitts, Miller, Jakob, Doherty, Tesler, Von Restorff, peak-end, default effect) and confirm
    rule 40.
46. CHECK: review with a tired one-thumb user in mind: one thing, one big action, the rest behind one menu.

---
Receipt code: focus-8516
