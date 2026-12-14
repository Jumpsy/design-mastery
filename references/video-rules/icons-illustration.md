# Icons and illustration rules (video-derived)

Format: IF condition THEN do; NEVER avoid (because). [support = independent videos]. Paraphrased; auto-caption sourced, medium confidence. Existing skill BANs and accessibility win on conflict.

- IF icons in SVG THEN use currentColor for fill/stroke, design on a grid (e.g. 32x32 frame), document stroke/radius/palette; NEVER embedded raster in SVG (because easy theming and clean nodes) [support 2]
- IF choosing an icon set THEN pick one consistent style (Heroicons, Feather, Phosphor) with same stroke weight; NEVER mixing icon styles (because wrong style breaks cohesion) [support 2]
- IF icon design THEN use circles and golden-ratio proportions; snap to the pixel grid on non-retina outputs; NEVER blurry half-pixel edges (because legibility) [support 2]
- IF icon clicked wrongly THEN match established mental models (gear equals settings) and label ambiguous ones; NEVER novel metaphors for standard actions (because recognition over recall) [support 2]
- IF custom illustration for app branding THEN generate or draw characters in a consistent style and animate them per context; NEVER mixing illustration styles (because unique character builds brand) [support 2]
- IF 3D app icon THEN preview at app size with standard view transform and high contrast to check readability; NEVER filmic washed-out preview (because icons are tiny) [support 2]
- IF icon construction THEN build icons from geometric primitives with boolean operations, work on a grid, check pixel preview and keep them simple; NEVER hand-drawn wobble (because precision and clarity at small sizes) [support 2]
- IF icon corners and strokes THEN round anchor corners about 1px and expand strokes before handing off; NEVER unexpanded strokes (because files may break on other machines) [support 2]
- IF icons contrast THEN verify contrast with background e.g. blue #007BFF on white; NEVER low-contrast icons (because low vision) [support 1]
- IF vector from a raster image in Photoshop THEN apply smart sharpen 250/6/15, surface blur 25/10, reduce to 9-10 colors and expand to vector; NEVER too many colors (because low color count gives clean vector) [support 1]
- IF building icons THEN use a 200x200 grid with 50px offset keyline, consistent corner radii and a shared stroke width (e.g. 15); NEVER ad hoc shapes (because consistent set) [support 1]
- IF isometric design THEN build on an isometric grid (shear 30, rotate -30 actions) and snap points at intersections; NEVER freehand (because accuracy) [support 1]
