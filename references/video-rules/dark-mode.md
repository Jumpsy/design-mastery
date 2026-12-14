# Dark mode rules (video-derived)

Format: IF condition THEN do; NEVER avoid (because). [support = independent videos]. Paraphrased; auto-caption sourced, medium confidence. Existing skill BANs and accessibility win on conflict.

- IF choosing dark surfaces THEN avoid pure black and pure white (21:1 is harsh); use dark grays such as #171717 base and #2E2E2E raised surfaces; NEVER pure #000 with pure #FFF text (because too much contrast causes halation and fatigue) [support 2]
- IF marketing claims THEN do not sell dark mode as healthier or as a battery feature; offer it because users want it (savings ~40 percent at full brightness but only 3 to 9 percent at 30-50 percent); NEVER claiming it cures eye strain (because evidence is mixed) [support 2]
- IF brand colors in dark mode THEN re-test and adjust saturated brand colors and the logo for dark surfaces; add variants; NEVER assuming the brand color works unchanged (because logos and errors wash out) [support 2]
- IF showing elevation in dark mode THEN use lighter surface grays for higher layers (card = surface raised, menu = surface overlay, two different grays); NEVER relying on drop shadows alone (because shadows nearly vanish on dark) [support 2]
- IF dark UI developed first THEN still design and test light mode; NEVER ignoring light mode because you never use it (because many users prefer it) [support 2]
- IF AMOLED or pure black theme THEN pure black suits OLED battery savings but use dark gray for surfaces to keep elevation readable; NEVER pure black everywhere including cards (because no depth separation) [support 2]
- IF dark academia or moody sites THEN verify contrast and avoid very dark wood-like brown against concrete or cold tones that clash; NEVER dark-on-dark contrast without harmony (because contrast must be harmonious) [support 2]
- IF large bright images in dark theme THEN dim them roughly 10 to 20 percent; NEVER full-brightness hero images on dark UI (because glare in dark context) [support 1]
- IF building dark mode tokens THEN map each semantic token (page, surface, raised, overlay, text) to a different base gray (page gray 900, text gray 100); do not invert by hand; NEVER naively inverting colors (because roles must be preserved: card lifts, borders show, errors read) [support 1]
- IF layering UI surfaces THEN step lightness up about 0.1 per level (OKLCH) for each layer; NEVER flat same-color panels (because depth through tonal layers) [support 1]
- IF organizing design tokens THEN keep primitives (blue 500) mode-independent; semantic tokens switch per mode; spacing and type sizes do not change with mode; NEVER adding a Dark mode to the primitives collection or binding components straight to primitives (because theming stays maintainable) [support 1]
- IF dark dashboards THEN audit vertical rhythm with equal spacing steps (e.g. 16/20) and consistent heights before decoration; NEVER inconsistent row heights (because dark UIs magnify misalignment) [support 1]
- IF emphasizing text on a dark UI THEN dim secondary text by lowering lightness (e.g. 60%) instead of raising white, since white is already max contrast; NEVER trying to make primary brighter (because you can only de-emphasize downward) [support 1]
- IF card on dark background THEN use HSL: card at roughly 10-20% lightness, title text around 90%, secondary around 70%; NEVER single gray everywhere (because HSL lightness makes tiers easy) [support 1]
