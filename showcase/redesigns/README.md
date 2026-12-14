# Before and after

Both studies preserve the original benchmark file and use fictional products. Each pair was captured in Chrome at 1280 × 820.

## HookRail landing page

| Before | After |
| --- | --- |
| [![Original HookRail landing page, with a dense dark dashboard and long headline](hookrail-before.png)](hookrail-before.png) | [![Redesigned HookRail landing page, with a short headline and an annotated delivery timeline](hookrail-after.png)](hookrail-after.png) |

The original starts with reliability claims and an interface mockup. The redesign makes the workflow the proof. One clearly labeled sample shows an event being saved, a failed attempt, a retry, and a successful response. The main link takes readers to the sample.

[Original benchmark source](../../benchmarks/outputs_v4_validation/01-web-landing-hero/index.html) · [Redesign source](hookrail.html)

## Kestrel Engine pricing

| Before | After |
| --- | --- |
| [![Original Kestrel Engine pricing view, with a large calculator before the three plans](kestrel-before.png)](kestrel-before.png) | [![Redesigned Kestrel Engine pricing view, with plan prices aligned and the billing selector beside them](kestrel-after.png)](kestrel-after.png) |

The redesign puts plan prices next to the billing choice, shows yearly totals when annual billing is selected, and removes checkout and certification claims from the demo. At narrow widths, the columns become a list in the same order.

[Original benchmark source](../../benchmarks/outputs_v4_validation/02-web-pricing/index.html) · [Redesign source](kestrel.html)

## Checks performed

Ran both redesigns in Chrome at widths of 320, 390, 768, and 1280 pixels with no horizontal overflow or page errors. Used the keyboard to activate the HookRail example link and change Kestrel’s billing cycle in both directions. Inspected the desktop screenshots. An axe-core scan at 390 pixels reported zero violations among the checks tagged WCAG 2.0 or 2.1 A and AA for both redesigns. Full screen-reader testing and the complete Design Mastery gate are pending.
