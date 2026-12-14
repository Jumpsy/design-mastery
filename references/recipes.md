# Layout recipes

Purpose: the rulebook says what to avoid. This file says what to build when a page must look expensive. Each recipe is a section you can paste, then adapt to the business. For long editorial pages, consider 5 to 7 when each supports real content. For task pages, use only recipes that help the user finish the task.

Shared base. Every skeleton assumes this and does not repeat it.
```css
*{box-sizing:border-box;margin:0}
:root{--pad:clamp(20px,4vw,64px);--ink:#14110f;--paper:#f2ece0;--accent:#d8452b;--ease:cubic-bezier(.16,1,.3,1)}
body{font:400 clamp(16px,1.1vw,18px)/1.55 system-ui,sans-serif;color:var(--ink);background:var(--paper)}
img{display:block;width:100%;height:100%;object-fit:cover}
.eyebrow{font:600 12px/1 ui-monospace,monospace;letter-spacing:.16em;text-transform:uppercase}
```
Rules that apply to all recipes: display type is one weight family with tight tracking (-0.02em to -0.05em) and line-height 0.85 to 1.0. Section padding is `clamp(72px,12vw,176px)` top and bottom unless the recipe says otherwise. Small text stays at 12 to 14px so the big type reads bigger. Honor `prefers-reduced-motion` on every motion item.

---

## 1. Full-bleed photo hero with readable scrim
**Fits:** restaurants, hotels, outfitters, venues, automotive, tours, any business with one great photograph.
**Composition**
1. Image fills 100svh edge to edge, nothing framed, nav floats transparent on top.
2. Headline sits bottom-left, 3 to 5 words, 8 to 12vw, in near-white.
3. A gradient scrim darkens only the bottom 55 percent and the top 120px (for the nav).
4. A single small line of facts (address, hours, year) sits bottom-right in mono caps.
5. One solid CTA, sharp or pill, in the accent color, under the headline.
**Numbers:** height 100svh (min 640px); h1 `clamp(56px,11vw,176px)`, line-height .88, tracking -0.04em; scrim `linear-gradient(to top, rgba(10,8,6,.78) 0%, rgba(10,8,6,.35) 45%, transparent 70%)`; text over photo must hit 4.5:1 against the darkest-lit part of the scrim. Colors by role: scrim ink #0a0806, text #fbf7ef, accent #e0502f.
```html
<header class="hero"><img src="hero.jpg" alt="Dining room at dusk">
  <nav class="eyebrow"><a href="#">Name</a><a href="#book">Reserve</a></nav>
  <h1>Fire,<br>salt, time.</h1><p class="eyebrow facts">14 Quay St / Tue to Sun</p></header>
```
```css
.hero{position:relative;min-height:100svh;display:grid;align-content:end;padding:var(--pad);color:#fbf7ef;isolation:isolate}
.hero>img{position:absolute;inset:0;z-index:-2}
.hero::after{content:"";position:absolute;inset:0;z-index:-1;
 background:linear-gradient(to top,rgba(10,8,6,.78),rgba(10,8,6,.3) 45%,transparent 70%),
            linear-gradient(to bottom,rgba(10,8,6,.5),transparent 140px)}
.hero nav{position:absolute;top:var(--pad);left:var(--pad);right:var(--pad);display:flex;justify-content:space-between}
.hero nav a{color:inherit;text-decoration:none}
.hero h1{font:800 clamp(56px,11vw,176px)/.88 "Archivo Black",Impact,sans-serif;letter-spacing:-.04em;max-width:11ch}
.facts{position:absolute;right:var(--pad);bottom:var(--pad);opacity:.85}
@media(max-width:700px){.facts{position:static;margin-top:20px}}
```
**Image:** one landscape-or-portrait photo, 2400px wide, subject in the lower-left-free area, shot with calm space where the type lands. Crop with `object-position` per breakpoint.
**Motion:** image scales 1.08 to 1.0 over 1.6s on load; headline lines rise 24px with 70ms stagger.
**Goes wrong:** a full-width dark rectangle behind the text (looks like a banner), a scrim that grays the whole photo, or a busy photo with no calm zone so text fights the subject.

---

## 2. Poster hero: giant type cropped by the edge
**Fits:** studios, agencies, bands, events, bars, fashion, anything with attitude.
**Composition**
1. The business name or one word is set at 22 to 34vw and bleeds off the left and bottom edges.
2. Tiny caps text (3 to 4 items) pinned in the corners gives scale contrast, 12px against 400px.
3. One cutout or photo overlaps the letters, half in front, half behind.
4. Ground is a saturated flat color, text is ink or paper, only one extra accent.
5. The CTA is a small circle or pill tucked into the letterform gap.
**Numbers:** word `font-size:clamp(140px,30vw,520px)`, line-height .74, tracking -0.06em, `margin-left:-.04em`, parent `overflow:hidden`; hero min-height 100svh; ground #e8ff3a with ink #111, or ground #1b3dff with paper #f4efe4.
```html
<section class="poster"><p class="eyebrow tl">Studio / 2019</p><p class="eyebrow tr">Lisbon</p>
 <h1>OBRA</h1><img class="cut" src="cutout.png" alt=""><a class="dot" href="#work">See work</a></section>
```
```css
.poster{position:relative;min-height:100svh;overflow:hidden;background:#e8ff3a;display:grid;align-items:end}
.poster h1{font:900 clamp(140px,30vw,520px)/.74 "Archivo Black",Impact,sans-serif;letter-spacing:-.06em;
 margin:0 0 -.06em -.04em;white-space:nowrap}
.tl,.tr{position:absolute;top:var(--pad)}.tl{left:var(--pad)}.tr{right:var(--pad)}
.cut{position:absolute;right:8%;bottom:0;height:78%;width:auto;object-fit:contain;z-index:2}
.dot{position:absolute;left:var(--pad);top:50%;width:112px;aspect-ratio:1;border-radius:50%;background:var(--ink);
 color:#e8ff3a;display:grid;place-items:center;text-align:center;font:700 13px/1.2 system-ui;text-decoration:none;
 transition:transform .4s var(--ease)}.dot:hover{transform:scale(1.12) rotate(-8deg)}
@media(max-width:700px){.poster h1{font-size:44vw}.cut{height:55%}}
```
**Image:** a transparent-background cutout (person, product, object), or none. Cutout edges must be clean; generate or mask it, never use a soft halo.
**Motion:** letters slide up from a clipped baseline, one at a time, 40ms apart; cutout parallax at 0.1 speed.
**Goes wrong:** type that fits inside the frame (the crop is the point), a tiny word (needs 4 to 6 letters), and mobile where the word shrinks to ordinary size. Keep it above 40vw on phones.

---

## 3. Split hero with offset image and overlapping panel
**Fits:** consultants, clinics, boutiques, architects, makers, B2B services that need warmth.
**Composition**
1. 12-column grid: copy takes columns 1 to 6, image takes 7 to 12 and runs to the viewport edge and to the top.
2. The image is tall (4:5) and pushed down 64px so it breaks the top line.
3. A solid color panel with the key offer overlaps the image bottom-left by 80px and the copy block.
4. Headline is serif, 6 to 8vw, with one word in italic.
5. A thin rule and a small caption sit under the image.
**Numbers:** grid `repeat(12,1fr)` gap 24px; image aspect 4/5, width spans cols 7 to 13 (bleeds right); panel 360px wide, padding 32px, overlap `margin-left:-80px`; h1 `clamp(44px,7vw,112px)`. Colors: ground #f3eee6, ink #1c1a17, panel #1f3d36, panel text #f3eee6.
```html
<section class="split"><div class="copy"><p class="eyebrow">Architecture / Oslo</p>
 <h1>Rooms that <em>listen</em></h1><p>One line of promise.</p></div>
 <figure><img src="room.jpg" alt=""><figcaption class="panel"><b>12</b> homes built since 2016. <a href="#">Start a project</a></figcaption></figure></section>
```
```css
.split{display:grid;grid-template-columns:repeat(12,1fr);gap:24px;padding:calc(var(--pad)*1.5) 0 var(--pad) var(--pad);align-items:start}
.copy{grid-column:1/7;padding-top:8vh}
.copy h1{font:500 clamp(44px,7vw,112px)/.95 Georgia,"Times New Roman",serif;letter-spacing:-.03em;margin:20px 0 24px}
.copy em{color:var(--accent)}
.split figure{grid-column:7/13;position:relative;margin-top:64px}
.split figure img{aspect-ratio:4/5;height:auto}
.panel{position:absolute;left:-80px;bottom:-40px;width:min(360px,80%);padding:32px;background:#1f3d36;color:#f3eee6;font-size:18px}
.panel b{font:700 64px/1 Georgia,serif;display:block}
@media(max-width:800px){.split{display:block;padding-right:var(--pad)}.panel{position:relative;left:0;bottom:0;margin-top:-48px}}
```
**Image:** one portrait photo of the work or place, 1600x2000. Warm, natural light, not a stock handshake.
**Motion:** image reveals with `clip-path:inset(0 0 100% 0)` to full over 1s; panel slides in 300ms later.
**Goes wrong:** panel covering the subject, equal-weight columns (the offset is what sells it), copy that is long. Keep it to a headline and one line.

---

## 4. Color-blocked sections with big type
**Fits:** any brand with 2 to 3 true colors: food, wellness, education, retail, events.
**Composition**
1. Three or four full-width bands, each one flat solid color, no gradients.
2. Each band holds one sentence at 6 to 9vw, left aligned, max 14 words.
3. Text color flips per band (ink on light, paper on dark) to force contrast.
4. A small supporting paragraph and link sit in the right third, aligned to the baseline.
5. Bands touch with no divider and no shadow; the color change is the divider.
**Numbers:** band `padding:clamp(80px,14vw,200px) var(--pad)`; sentence `clamp(40px,7.5vw,120px)`, line-height 1, tracking -0.035em, `max-width:14ch`; support 17px, max 36ch. Palette by role: band A #f6f0e4, B #ff5a36, C #11322b, D #f2b8d2; text ink #14110f or paper #f6f0e4.
```html
<section class="band b1"><h2>Bread is <em>patient</em> work.</h2><p>Side note.<a href="#">Read more</a></p></section>
<section class="band b2"><h2>So are we.</h2><p>Side note.</p></section>
```
```css
.band{display:grid;grid-template-columns:repeat(12,1fr);gap:24px;align-items:end;padding:clamp(80px,14vw,200px) var(--pad)}
.band h2{grid-column:1/9;font:800 clamp(40px,7.5vw,120px)/1 "Archivo Black",Impact,sans-serif;letter-spacing:-.035em}
.band p{grid-column:10/13;max-width:36ch;font-size:17px}
.band em{font-style:italic;font-family:Georgia,serif;font-weight:400}
.b1{background:#f6f0e4}.b2{background:#ff5a36}.b3{background:#11322b;color:#f6f0e4}.b4{background:#f2b8d2}
@media(max-width:800px){.band h2,.band p{grid-column:1/-1}}
```
**Image:** none required; add one cutout sticker or illustration per band, rotated 3 to 6 degrees, to avoid a flat feel.
**Motion:** background color is the interaction: the nav bar swaps its own color to match the band in view (IntersectionObserver sets `data-theme`).
**Goes wrong:** four pastel bands of similar lightness (no change), more than three hues, gradients between bands, and paragraphs inside the band that grow the text smaller than 17px.

---

## 5. Editorial two-column with pinned image
**Fits:** hospitality stories, brands with a founder narrative, craft makers, long-form services.
**Composition**
1. Left column (5 of 12) holds a tall image, `position:sticky`, pinned for the length of the section.
2. Right column (6 of 12, offset 1) scrolls three to five text beats with big pull-line headings.
3. The pinned image swaps as each beat enters (crossfade between 3 to 4 photos).
4. Each beat has a mono number, an h3 at 36 to 56px, one paragraph of 60 characters measure.
5. A hairline separates beats, and a margin note in small caps floats beside the paragraph.
**Numbers:** grid columns `5fr 6fr` gap `clamp(32px,6vw,96px)`; sticky `top:var(--pad); height:calc(100svh - 2*var(--pad))`; beat min-height 80svh; h3 `clamp(30px,3.6vw,56px)`; body max-width 56ch. Colors: ground #f4efe6, ink #1b1814, hairline rgba(27,24,20,.18).
```html
<section class="story"><div class="pin"><img data-i="0" src="a.jpg" alt=""><img data-i="1" src="b.jpg" alt=""></div>
 <div class="beats"><article data-i="0"><span class="eyebrow">01</span><h3>The first oven</h3><p>...</p></article>
 <article data-i="1"><span class="eyebrow">02</span><h3>The second room</h3><p>...</p></article></div></section>
```
```css
.story{display:grid;grid-template-columns:5fr 6fr;gap:clamp(32px,6vw,96px);padding:0 var(--pad)}
.pin{position:sticky;top:var(--pad);height:calc(100svh - 2*var(--pad));margin-block:var(--pad);overflow:hidden}
.pin img{position:absolute;inset:0;opacity:0;transition:opacity .8s}.pin img.on{opacity:1}
.beats article{min-height:80svh;padding:clamp(48px,8vw,120px) 0;border-top:1px solid rgba(27,24,20,.18)}
.beats h3{font:500 clamp(30px,3.6vw,56px)/1.05 Georgia,serif;letter-spacing:-.02em;margin:16px 0}
.beats p{max-width:56ch}
@media(max-width:800px){.story{display:block}.pin{position:relative;height:60svh;top:0}}
```
```js
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)document.querySelectorAll('.pin img').forEach(i=>i.classList.toggle('on',i.dataset.i===e.target.dataset.i))}),{rootMargin:'-45% 0px -45% 0px'});
document.querySelectorAll('.beats article').forEach(a=>io.observe(a));
```
**Image:** 3 to 4 portrait photos, same aspect (3/4), consistent color grade.
**Motion:** the pinned image crossfade driven by the beat in view.
**Goes wrong:** sticky inside a parent with `overflow:hidden` (silently breaks pinning), mobile that keeps the pin and eats the screen, and a crossfade with images of different grade.

---

## 6. Index list with hover image reveal
**Fits:** portfolios, menus of services, product lines, case studies, galleries, a restaurant's dishes.
**Composition**
1. A plain list of 6 to 12 rows, each row a hairline-separated line with a number, a title at 5 to 8vw, and a year or tag on the right.
2. Idle state: all rows in mid-gray ink. Hovered row goes full ink, the rest dim to 35 percent.
3. A cursor-following image (240 x 320) appears and tilts toward the cursor direction.
4. The row nudges 16px right on hover; nothing else moves.
5. On touch, each row expands to show its image inline.
**Numbers:** row padding `clamp(16px,2.4vw,32px) 0`; title `clamp(36px,7vw,112px)`, line-height .95, tracking -0.03em; tag 13px mono; reveal image 240x320, `z-index:5`, `pointer-events:none`. Colors: ground #101010, ink #f1ece1, dim rgba(241,236,225,.35) (works light too).
```html
<ul class="idx"><li><a href="#" data-img="a.jpg"><span class="eyebrow">01</span><b>Harbour House</b><span class="eyebrow">2024</span></a></li>
 <li><a href="#" data-img="b.jpg"><span class="eyebrow">02</span><b>Salt Chapel</b><span class="eyebrow">2023</span></a></li></ul>
<img id="peek" alt="">
```
```css
.idx{list-style:none;padding:0 var(--pad)}.idx:hover a{opacity:.35}.idx a:hover{opacity:1;transform:translateX(16px)}
.idx a{display:grid;grid-template-columns:5ch 1fr auto;align-items:baseline;gap:24px;padding:clamp(16px,2.4vw,32px) 0;
 border-top:1px solid rgba(241,236,225,.2);color:inherit;text-decoration:none;transition:opacity .25s,transform .4s var(--ease)}
.idx b{font:700 clamp(36px,7vw,112px)/.95 "Archivo Black",Impact,sans-serif;letter-spacing:-.03em}
#peek{position:fixed;left:0;top:0;width:240px;height:320px;object-fit:cover;opacity:0;pointer-events:none;z-index:5;
 transition:opacity .2s;will-change:transform}
@media(hover:none){#peek{display:none}}
```
```js
const p=document.getElementById('peek');let x=0,y=0,tx=0,ty=0;
addEventListener('pointermove',e=>{tx=e.clientX;ty=e.clientY});
document.querySelectorAll('.idx a').forEach(a=>{a.onmouseenter=()=>{p.src=a.dataset.img;p.style.opacity=1};a.onmouseleave=()=>p.style.opacity=0});
(function f(){x+=(tx-x)*.14;y+=(ty-y)*.14;p.style.transform=`translate(${x+24}px,${y-160}px) rotate(${(tx-x)*.05}deg)`;requestAnimationFrame(f)})();
```
**Image:** one portrait crop per row, 3/4, prepared at 600px.
**Motion:** the eased cursor follow is the whole recipe; lag factor .14.
**Goes wrong:** image that jumps instead of easing, hover-only content with no touch fallback, rows so short the title drops under 36px.

---

## 7. Horizontal scroll gallery
**Fits:** photographers, venues, real estate, retail collections, a dish or product lineup.
**Composition**
1. A section titled with one big word, then a track of 6 to 9 images scrolling sideways.
2. Cards are mixed sizes: 3 tall (4/5), 2 wide (4/3), 1 square, all 70vh high lined by their bottoms.
3. Each card carries a caption beneath: number left, name right, 12px mono.
4. The track starts offset by the page padding and ends with a "view all" card in accent color.
5. A thin progress line under the track fills as you scroll it.
**Numbers:** track `display:flex; gap:clamp(12px,2vw,28px); overflow-x:auto; scroll-snap-type:x proximity`; card height `clamp(320px,70vh,720px)`; widths follow aspect ratio; end padding `var(--pad)`. Colors: ground #ece5d8, ink #16130f, end card #d8452b.
```html
<section class="gal"><h2>Rooms</h2><div class="track">
 <figure style="aspect-ratio:4/5"><img src="1.jpg" alt=""><figcaption><span>01</span><span>Loft</span></figcaption></figure>
 <figure style="aspect-ratio:4/3"><img src="2.jpg" alt=""><figcaption><span>02</span><span>Garden</span></figcaption></figure>
 <a class="more" href="#">All rooms</a></div><i class="bar"></i></section>
```
```css
.gal{padding:clamp(72px,12vw,176px) 0}.gal h2{font:800 clamp(64px,14vw,220px)/.85 "Archivo Black",Impact,sans-serif;padding:0 var(--pad);letter-spacing:-.05em;margin-bottom:40px}
.track{display:flex;align-items:flex-end;gap:clamp(12px,2vw,28px);overflow-x:auto;padding:0 var(--pad) 16px;scroll-snap-type:x proximity;scrollbar-width:none}
.track figure{flex:none;height:clamp(320px,70vh,720px);scroll-snap-align:start}
.track figcaption{display:flex;justify-content:space-between;font:12px ui-monospace,monospace;padding-top:8px}
.track figure img{height:calc(100% - 28px)}
.more{flex:none;height:clamp(320px,70vh,720px);width:260px;display:grid;place-items:center;background:#d8452b;color:#fff;font:800 28px system-ui;text-decoration:none}
.bar{display:block;height:2px;margin:12px var(--pad) 0;background:linear-gradient(var(--ink),var(--ink)) 0/var(--p,0%) 100% no-repeat,rgba(0,0,0,.15)}
```
```js
const t=document.querySelector('.track');t.onscroll=()=>t.nextElementSibling.style.setProperty('--p',100*t.scrollLeft/(t.scrollWidth-t.clientWidth)+'%');
```
**Image:** mixed aspect photos with a unified grade; at least 2 should be detail shots.
**Motion:** native sideways scroll with drag-to-scroll on desktop; progress line.
**Goes wrong:** hijacking vertical scroll into horizontal (users hate it), no scroll hint on desktop (leave the next card half visible), uniform card sizes (reads as a carousel template).

---

## 8. Big-number strip and timeline
**Fits:** firms with real figures, studios with history, nonprofits, manufacturers, schools.
**Composition**
1. Three to four numbers in a row, each at 9 to 14vw, across a full-width dark or colored band.
2. Under each number sits one 14px line saying what it counts, plain nouns.
3. Numbers are real and specific (1,284, not 1,000+); one carries a unit in a smaller size.
4. A timeline strip follows: one horizontal rule with 5 to 7 year marks, dots on the line, text alternates above and below.
5. The last mark is filled with accent and labeled "now".
**Numbers:** numeral `clamp(72px,12vw,200px)`, line-height .85, `font-variant-numeric:tabular-nums`, tracking -0.05em; label 14px, 28ch; timeline gap by `repeat(6,1fr)`; dot 14px. Colors: band #102a24, numerals #f3e9d0, labels rgba(243,233,208,.7), now-dot #ff7a3d.
```html
<section class="nums"><div><b>1,284</b><span>loaves baked this week</span></div><div><b>9<small>yrs</small></b><span>same flour mill</span></div><div><b>3</b><span>people at the oven</span></div></section>
<ol class="tl"><li><i></i><b>2016</b>First stall</li><li><i></i><b>2019</b>Shop opens</li><li class="now"><i></i><b>Now</b>Two ovens</li></ol>
```
```css
.nums{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:var(--pad);background:#102a24;color:#f3e9d0;padding:clamp(72px,10vw,150px) var(--pad)}
.nums b{display:block;font:800 clamp(72px,12vw,200px)/.85 "Archivo Black",Impact,sans-serif;letter-spacing:-.05em;font-variant-numeric:tabular-nums}
.nums small{font-size:.28em;letter-spacing:0;margin-left:6px}.nums span{display:block;margin-top:16px;max-width:28ch;font-size:14px;opacity:.75}
.tl{list-style:none;display:grid;grid-auto-flow:column;grid-auto-columns:1fr;padding:80px var(--pad);position:relative}
.tl::before{content:"";position:absolute;left:var(--pad);right:var(--pad);top:50%;height:1px;background:var(--ink)}
.tl li{position:relative;font-size:14px;text-align:center}.tl li:nth-child(odd){transform:translateY(-44px)}.tl li:nth-child(even){transform:translateY(44px)}
.tl i{position:absolute;left:50%;width:14px;height:14px;margin-left:-7px;border-radius:50%;background:var(--ink)}
.tl li:nth-child(odd) i{top:calc(100% + 30px)}.tl li:nth-child(even) i{bottom:calc(100% + 30px)}.tl .now i{background:#ff7a3d}
.tl b{display:block;font:700 28px Georgia,serif}
@media(max-width:700px){.tl{grid-auto-flow:row;gap:28px}.tl::before,.tl i{display:none}.tl li{transform:none!important;text-align:left}}
```
**Image:** none; optionally a faint full-bleed texture at 8 percent.
**Motion:** numbers count up once on entry over 1.2s (ease-out), rounding to the final real value.
**Goes wrong:** invented or round numbers, four numbers that all mean the same thing, labels in 11px gray, a count animation that loops.

---

## 9. Product or menu grid with varied card sizes
**Fits:** restaurants, bakeries, shops, makers, galleries, rental fleets.
**Composition**
1. A 12-column grid where cards span 3, 4, 5, 6, or 8 columns, never a uniform row.
2. The hero card spans 8 columns x 2 rows with the photo fill; the rest tile around it.
3. Each card is the photograph, with name and price printed on the image bottom edge, not in a box.
4. Two cards are solid color tiles with a single large word or price, to give the grid rhythm.
5. Grid gap is small (8 to 12px) so the photos read as one collage.
**Numbers:** `grid-template-columns:repeat(12,1fr); grid-auto-rows:clamp(160px,18vw,280px); gap:10px`; spans: A 8x2, B 4x1, C 4x1, D 3x1 solid, E 5x1, F 4x2. Card label 15px, price in mono. Colors: ground #efe7d8, solid tiles #d8452b and #1f3d36, label gradient rgba(0,0,0,.6) to 0.
```html
<section class="grid"><a class="c a"><img src="1.jpg" alt=""><span>Sourdough <em>6.50</em></span></a>
 <a class="c b"><img src="2.jpg" alt=""><span>Rye <em>7.00</em></span></a>
 <a class="c t1"><b>New</b><span>Cardamom bun</span></a> ...</section>
```
```css
.grid{display:grid;grid-template-columns:repeat(12,1fr);grid-auto-rows:clamp(160px,18vw,280px);gap:10px;padding:0 var(--pad)}
.c{position:relative;overflow:hidden;color:#fff;text-decoration:none;display:flex;align-items:flex-end}
.c img{position:absolute;inset:0;transition:transform .8s var(--ease)}.c:hover img{transform:scale(1.06)}
.c span{position:relative;width:100%;padding:40px 16px 14px;font:600 15px system-ui;display:flex;justify-content:space-between;
 background:linear-gradient(to top,rgba(0,0,0,.6),transparent)}
.c em{font:500 14px ui-monospace,monospace;font-style:normal}
.a{grid-column:span 8;grid-row:span 2}.b{grid-column:span 4}.t1{grid-column:span 3;background:#d8452b;padding:16px}
.t1 b{font:800 clamp(40px,6vw,96px)/.9 "Archivo Black",Impact,sans-serif;display:block}.t1 span{background:none;padding:0}
@media(max-width:800px){.grid{grid-template-columns:repeat(2,1fr)}.c{grid-column:span 1!important}.a{grid-column:span 2!important}}
```
**Image:** every photo shot on the same surface and light, 4/3 or 1/1 crops allowed; one hero image of at least 2000px wide.
**Motion:** hover zooms the photo 6 percent in 800ms while the label stays fixed.
**Goes wrong:** white cards with shadows around photos, uneven photo quality, and text labels placed over bright photo areas with no gradient.

---

## 10. Testimonial-free proof: process, tools, before and after
**Fits:** trades, studios, agencies, renovation, skin and hair, repair, software services.
**Composition**
1. Left: a numbered process, 4 steps, each with the time it takes and what the client does.
2. Center or right: a tools-and-materials list set in a bordered mono table with real names.
3. Below: a before and after image comparison with a draggable divider, full container width.
4. Beside it, three measured facts from that one job (days, cost range, size).
5. The whole block reads as evidence, so no quotes, stars, or logos.
**Numbers:** process grid `4rem 1fr auto` rows, 20 to 28px titles; comparison aspect 16/9, max-width 1200px, divider handle 44px circle; facts mono 13px. Colors: ground #f1ede4, rules rgba(0,0,0,.16), handle #fff with 1px ink border, labels "Before" "After" as 12px caps chips.
```html
<ol class="proc"><li><b>01</b><div>Measure on site<p>You: show us the room.</p></div><i>1 day</i></li><li><b>02</b>...</li></ol>
<div class="ba" style="--x:50%"><img src="after.jpg" alt="After"><img class="bf" src="before.jpg" alt="Before"><input type="range" min="0" max="100" value="50" aria-label="Compare"></div>
```
```css
.proc{list-style:none;padding:0 var(--pad)}.proc li{display:grid;grid-template-columns:4rem 1fr auto;gap:20px;padding:22px 0;border-top:1px solid rgba(0,0,0,.16);align-items:baseline}
.proc b{font:700 28px ui-monospace,monospace}.proc div{font:600 clamp(20px,2.2vw,28px)/1.2 system-ui}.proc p{font:400 15px system-ui;opacity:.7;margin-top:6px}.proc i{font:13px ui-monospace,monospace}
.ba{position:relative;aspect-ratio:16/9;max-width:1200px;margin:48px auto;overflow:hidden}
.ba img{position:absolute;inset:0}.ba .bf{clip-path:inset(0 calc(100% - var(--x)) 0 0)}
.ba::after{content:"";position:absolute;top:0;bottom:0;left:var(--x);width:2px;background:#fff;pointer-events:none}
.ba input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize}
```
```js
const ba=document.querySelector('.ba');ba.querySelector('input').oninput=e=>ba.style.setProperty('--x',e.target.value+'%');
```
**Image:** a matched pair, same camera position and lens, tripod height; two or three pairs if the business has them.
**Motion:** the slider itself; on first view it auto-sweeps 50 to 70 to 50 once.
**Goes wrong:** before and after shot from different angles, a process with generic steps ("Discovery, Strategy, Delivery"), tool lists with no real names.

---

## 11. Full-bleed band with caption
**Fits:** any page that needs a breath between dense sections: places, products in use, behind the scenes.
**Composition**
1. One image, edge to edge, 60 to 80svh tall, no text over it.
2. The image has a slow parallax: it is taller than its frame and drifts 10 percent.
3. Below the image, a caption row: a number and place on the left, one sentence on the right in italic serif.
4. The caption row sits on the page ground and aligns to the 12-column grid (cols 1 to 3 and 7 to 12).
5. A thin accent rule or a small rotated stamp (a badge) overlaps the lower image edge.
**Numbers:** frame `height:clamp(420px,72svh,820px)`; inner image `height:120%`, translateY driven from -10% to 0; caption padding 16px var(--pad); caption text 15px and 20px italic. Colors: page ground, ink, stamp #d8452b with paper text.
```html
<figure class="band-img"><div class="frame"><img src="wide.jpg" alt="Orchard in autumn"></div>
 <figcaption><span class="eyebrow">Fig. 03 / Orchard</span><em>Picked by hand, pressed the same day.</em></figcaption></figure>
```
```css
.band-img .frame{height:clamp(420px,72svh,820px);overflow:hidden;position:relative}
.band-img img{position:absolute;left:0;top:-10%;height:120%;will-change:transform;transform:translateY(calc(var(--py,0)*1px))}
.band-img figcaption{display:grid;grid-template-columns:repeat(12,1fr);gap:24px;padding:16px var(--pad)}
.band-img figcaption span{grid-column:1/4}.band-img em{grid-column:7/13;font:italic 20px/1.35 Georgia,serif}
@media(max-width:700px){.band-img figcaption span,.band-img em{grid-column:1/-1}}
```
```js
const fr=document.querySelector('.band-img .frame');addEventListener('scroll',()=>{const r=fr.getBoundingClientRect();fr.style.setProperty('--py',(r.top/innerHeight)*-60)},{passive:true});
```
**Image:** one wide landscape, 2800px, with texture and depth; no people staring at camera.
**Motion:** parallax drift only. No fade-ins on top.
**Goes wrong:** putting a headline over it (that is recipe 1), a low-res crop stretched wide, and parallax that exposes the frame edge on short screens (keep 120 percent height).

---

## 12. Sticky chapter navigation
**Fits:** long single pages: farms, schools, festivals, firms with many offers, event pages.
**Composition**
1. A slim left rail (or top bar on mobile) lists 4 to 6 chapters, each with a number and a one-word name.
2. The rail stays fixed and the active chapter is full ink with a growing line beside it; the rest are 40 percent.
3. Each chapter section opens with a giant chapter number (15vw) in outline or low-contrast tone.
4. The rail swaps color to stay legible against light and dark sections using `mix-blend-mode:difference`.
5. Clicking scrolls smoothly and updates the URL hash.
**Numbers:** rail `position:fixed; left:var(--pad); top:50%; translateY(-50%)`; item 13px mono caps; line 24px to 56px on active; chapter number `clamp(120px,15vw,260px)`, `-webkit-text-stroke:1px`; content left padding 140px on desktop. Colors: rail #fff with blend difference.
```html
<nav class="rail"><a href="#c1" class="on">01 Land</a><a href="#c2">02 Stay</a><a href="#c3">03 Eat</a></nav>
<section id="c1" class="chap"><span class="no">01</span><h2>The land</h2>...</section>
```
```css
html{scroll-behavior:smooth;scroll-padding-top:40px}
.rail{position:fixed;left:var(--pad);top:50%;transform:translateY(-50%);z-index:20;display:grid;gap:14px;mix-blend-mode:difference;color:#fff}
.rail a{font:600 13px ui-monospace,monospace;letter-spacing:.14em;text-transform:uppercase;text-decoration:none;color:inherit;opacity:.4;display:flex;align-items:center;gap:10px;transition:opacity .3s}
.rail a::before{content:"";width:12px;height:1px;background:currentColor;transition:width .4s var(--ease)}
.rail a.on{opacity:1}.rail a.on::before{width:44px}
.chap{padding:clamp(72px,12vw,176px) var(--pad) clamp(72px,12vw,176px) clamp(140px,12vw,200px);position:relative}
.no{font:900 clamp(120px,15vw,260px)/.8 system-ui;color:transparent;-webkit-text-stroke:1px currentColor;display:block;margin-bottom:24px}
@media(max-width:900px){.rail{top:0;left:0;right:0;transform:none;display:flex;justify-content:space-around;padding:12px}.chap{padding-left:var(--pad)}}
```
```js
const L=[...document.querySelectorAll('.rail a')];
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)L.forEach(a=>a.classList.toggle('on',a.hash==='#'+e.target.id))}),{rootMargin:'-45% 0px -50% 0px'});
document.querySelectorAll('.chap').forEach(s=>io.observe(s));
```
**Image:** none required; chapters bring their own recipes (5, 7, 11).
**Motion:** the growing active line and opacity swap.
**Goes wrong:** a rail overlapping content on tablets, more than 6 chapters, rail color that vanishes on a mid-tone section (difference blend solves it only if text is white).

---

## 13. Giant footer wordmark
**Fits:** every brand. The cheapest memorable ending a page can have.
**Composition**
1. Footer ground is the darkest or most saturated color on the page.
2. Top part holds 3 to 4 compact link columns, address, and hours in 14px text.
3. The brand name fills the full width underneath, 18 to 26vw, clipped by the bottom edge.
4. A tiny legal line sits above the wordmark, not below it.
5. On hover the wordmark letters shift color one at a time or fill with a photo.
**Numbers:** wordmark `font-size:clamp(80px,22vw,420px)`, line-height .78, tracking -0.06em, `white-space:nowrap`, `margin-bottom:-.12em`, parent `overflow:hidden`; columns `repeat(4,1fr)` gap 24px; padding-top 96px. Colors: ground #14110f, text #f2ece0, wordmark #f2ece0 or accent #d8452b.
```html
<footer class="foot"><div class="cols"><div><h4 class="eyebrow">Visit</h4><p>14 Quay St<br>Tue to Sun, 8 to 4</p></div><div><h4 class="eyebrow">Follow</h4><p>Instagram</p></div></div>
 <p class="legal">Copyright 2026. Company no. 12345.</p><div class="mark" aria-hidden="true">HEARTH</div></footer>
```
```css
.foot{background:#14110f;color:#f2ece0;padding:96px var(--pad) 0;overflow:hidden}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:24px;font-size:14px}
.cols h4{margin-bottom:12px;opacity:.6}
.legal{font-size:12px;opacity:.5;margin:72px 0 12px}
.mark{font:900 clamp(80px,22vw,420px)/.78 "Archivo Black",Impact,sans-serif;letter-spacing:-.06em;white-space:nowrap;margin:0 0 -.12em -.03em;
 background:linear-gradient(#f2ece0,#f2ece0) 0/0% 100% no-repeat,#f2ece0;-webkit-background-clip:text;background-clip:text;color:#f2ece0;transition:color .4s}
.mark:hover{color:#d8452b}
```
**Image:** none. Optional: `background:url(texture.jpg)` clipped to text for a photographic wordmark.
**Motion:** letters rise from below the clip edge when the footer enters (translateY 100% to 0, 50ms stagger).
**Goes wrong:** a long name that forces a tiny font size (use a short mark or initials), wordmark not cropped (it should kiss or cross the bottom edge), copyright below the mark where nobody sees it.

---

## 14. Map and hours panel
**Fits:** restaurants, shops, clinics, studios, venues, anything with a door.
**Composition**
1. A two-part block: left 7 columns is a styled map or a hand-cropped photo of the street; right 5 columns is a solid color panel.
2. Panel holds today's status in giant type ("Open until 10") computed live, then the full hours table.
3. Hours table uses tabular numbers, today's row is highlighted with a filled bar.
4. Address is a large tappable link that opens directions; phone is one tap.
5. A small hand-written note ("Look for the green door") gives the place a voice.
**Numbers:** grid `7fr 5fr`, min-height 560px; status `clamp(40px,5vw,80px)`; table row padding 12px, 16px mono-free tabular numerals; address 24px. Colors: panel #1f3d36, text #f3eee6, today bar rgba(243,238,230,.14), open dot #7be08a, closed dot #ff7a5c.
```html
<section class="visit"><div class="map"><img src="street.jpg" alt="The green door on Quay St"></div>
 <div class="info"><p class="status eyebrow"><i></i><span id="st">Open</span></p><h2 id="until">Open until 10pm</h2>
 <table id="hrs"><tr><td>Mon</td><td>Closed</td></tr><tr><td>Tue</td><td>8am to 10pm</td></tr></table>
 <a class="addr" href="https://maps.google.com/?q=14+Quay+St">14 Quay St, Lisbon</a><a href="tel:+351000000">Call us</a></div></section>
```
```css
.visit{display:grid;grid-template-columns:7fr 5fr;min-height:560px}
.info{background:#1f3d36;color:#f3eee6;padding:clamp(32px,5vw,72px);display:flex;flex-direction:column;gap:20px}
.info h2{font:700 clamp(40px,5vw,80px)/.95 Georgia,serif;letter-spacing:-.03em}
.status i{display:inline-block;width:10px;height:10px;border-radius:50%;background:#7be08a;margin-right:8px;box-shadow:0 0 0 4px rgba(123,224,138,.25)}
table{border-collapse:collapse;font-variant-numeric:tabular-nums}td{padding:12px 0;border-bottom:1px solid rgba(243,238,230,.18)}td:last-child{text-align:right}
tr.today td{background:rgba(243,238,230,.14);padding-inline:10px}
.addr{font:600 24px/1.2 system-ui;color:inherit}
@media(max-width:800px){.visit{grid-template-columns:1fr}.map{height:320px}}
```
```js
const H={0:null,1:[8,22],2:[8,22]};const d=new Date(),h=H[d.getDay()],o=h&&d.getHours()>=h[0]&&d.getHours()<h[1];
document.getElementById('until').textContent=o?`Open until ${h[1]-12}pm`:'Closed now';document.querySelectorAll('#hrs tr')[d.getDay()-1]?.classList.add('today');
```
**Image:** a photographed storefront or a muted custom map; avoid the default embedded map frame unless restyled (grayscale plus ink tint).
**Motion:** status dot pulses softly when open (2.4s, 25 percent halo).
**Goes wrong:** hours as a gray paragraph, hardcoded "Open now", and a map iframe with all default colors that breaks the palette.

---

## 15. Booking and CTA block
**Fits:** restaurants, salons, studios, tours, consultants, classes, any page ending in one conversion.
**Composition**
1. A full-width accent-color section with a two-line headline at 8 to 10vw: the ask in the first line, the reassurance in the second.
2. A compact form (3 fields maximum) sits right in a paper-colored card that tilts 1 degree.
3. Chosen date or party size uses large tap buttons instead of dropdowns.
4. A tiny line under the submit gives the actual response time and the human who answers.
5. Page has only one primary CTA style; this block repeats it, large.
**Numbers:** section padding `clamp(80px,12vw,176px) var(--pad)`; h2 `clamp(48px,9vw,144px)` line-height .9; card width `min(440px,100%)`, padding 28px, radius 4 or 24 consistent with the site; inputs 56px high, 17px text (stops iOS zoom); submit 64px high. Colors: ground #d8452b, text #fff7ec, card #fff7ec with ink #14110f, submit #14110f.
```html
<section class="book" id="book"><h2>Save a table.<br>We will hold it.</h2>
 <form><label>Name<input name="n" required></label><fieldset><legend>Guests</legend><button type="button">2</button><button type="button">4</button><button type="button">6+</button></fieldset>
 <label>Date<input type="date" required></label><button class="go">Request</button><p>Anna replies within the hour, 8 to 6.</p></form></section>
```
```css
.book{background:#d8452b;color:#fff7ec;padding:clamp(80px,12vw,176px) var(--pad);display:grid;grid-template-columns:1.2fr minmax(300px,440px);gap:clamp(32px,6vw,96px);align-items:center}
.book h2{font:800 clamp(48px,9vw,144px)/.9 "Archivo Black",Impact,sans-serif;letter-spacing:-.04em}
.book form{background:#fff7ec;color:#14110f;padding:28px;display:grid;gap:16px;transform:rotate(1deg)}
.book label,.book legend{font:600 12px ui-monospace,monospace;letter-spacing:.14em;text-transform:uppercase}
.book input{display:block;width:100%;height:56px;font-size:17px;border:1.5px solid #14110f;padding:0 14px;margin-top:6px;background:transparent}
.book fieldset{border:0;display:flex;gap:8px;flex-wrap:wrap}.book fieldset button{flex:1;height:56px;border:1.5px solid #14110f;background:none;font:600 17px system-ui}
.book fieldset button.on{background:#14110f;color:#fff7ec}.go{height:64px;background:#14110f;color:#fff7ec;border:0;font:700 17px system-ui}
@media(max-width:800px){.book{grid-template-columns:1fr}}
```
**Image:** none; the color is the image. Optionally a sticker cutout overlapping the card corner.
**Motion:** selected tap-button snaps with a 120ms scale; submit shows an inline confirmation, no modal.
**Goes wrong:** more than 3 fields, a gray submit button, a form on a white page with no color change (the block must read as the destination), and no stated response time.

---

## 16. Dark-mode variant (cinematic dark)
**Fits:** bars, venues, studios, automotive, audio, film, night-time and premium goods.
**Composition**
1. Page ground is a warm near-black, never pure #000, with text in warm off-white; one bright accent used at under 5 percent of the area.
2. Depth comes from three ground steps (#0f0d0b, #171411, #211d18), not from shadows or glow.
3. Photography carries color; images are slightly lifted (brightness 1.05) and sit full-bleed.
4. Display type is light weight or condensed uppercase at huge scale; body is 17px at 80 percent opacity.
5. One section flips to a light paper band for contrast and a place to rest the eyes.
**Numbers:** ground steps #0f0d0b / #171411 / #211d18; text #efe8dc, secondary rgba(239,232,220,.62), hairline rgba(239,232,220,.14); accent #ffb347 (amber) or #ff4f3a; display `clamp(48px,9vw,150px)`, weight 300 or 800 caps, never 500; contrast body 7:1 minimum.
```html
<main class="dk"><section class="s1"><h2>After <em>dark</em></h2></section><section class="s2"><div class="card">...</div></section><section class="paper">...</section></main>
```
```css
.dk{--g1:#0f0d0b;--g2:#171411;--g3:#211d18;--tx:#efe8dc;--mut:rgba(239,232,220,.62);--hair:rgba(239,232,220,.14);--ac:#ffb347;
 background:var(--g1);color:var(--tx)}
.dk h2{font:300 clamp(48px,9vw,150px)/.92 "Helvetica Neue",Arial,sans-serif;letter-spacing:-.045em}
.dk h2 em{font-style:normal;color:var(--ac)}
.dk section{padding:clamp(72px,12vw,176px) var(--pad);border-top:1px solid var(--hair)}
.dk .s2{background:var(--g2)}.dk .card{background:var(--g3);border:1px solid var(--hair);padding:32px;border-radius:2px}
.dk p{color:var(--mut)}.dk a{color:var(--ac)}.dk .paper{background:var(--paper);color:var(--ink)}.dk .paper p{color:rgba(20,17,15,.7)}
.dk img{filter:brightness(1.05) contrast(1.04)}
.dk :focus-visible{outline:2px solid var(--ac);outline-offset:3px}
```
**Image:** moody but exposed photos; shadows should keep detail. Avoid neon gradient blobs.
**Motion:** a very slow ambient shift: a warm light spot follows the pointer at 12 percent opacity (one per page).
**Goes wrong:** pure black plus pure white (harsh), glows and blurred orbs standing in for depth, gray-on-black body copy under 4.5:1, accent used on everything.

---

## 17. Marquee band
**Fits:** any brand with a short list of offers, places, or values; a rhythm break between heavy sections.
**Composition**
1. A single strip, 90 to 140px tall, full width, on the accent or ink color.
2. One line of 5 to 8 words repeats, separated by a small shape (star, dot, or glyph).
3. Type is 5 to 7vw, uppercase or italic serif, tight tracking.
4. It sits between a dense section and an airy one, and rotates -2 degrees if the page is playful.
5. It pauses on hover and stops entirely under reduced motion.
**Numbers:** font `clamp(32px,6vw,88px)`; gap 48px; duration 28s linear; height auto with 16px padding. Colors: ground #14110f, text #f2ece0, separator #ffb347.
```html
<div class="mq" aria-hidden="true"><div><span>Slow bread</span><span>Long ferment</span><span>Local grain</span></div><div><span>Slow bread</span><span>Long ferment</span><span>Local grain</span></div></div>
```
```css
.mq{display:flex;overflow:hidden;background:#14110f;color:#f2ece0;padding:16px 0;white-space:nowrap}
.mq div{display:flex;flex:none;gap:48px;padding-right:48px;animation:mq 28s linear infinite}
.mq span{font:800 clamp(32px,6vw,88px)/1 "Archivo Black",Impact,sans-serif;letter-spacing:-.03em;text-transform:uppercase}
.mq span::after{content:"\2726";color:#ffb347;margin-left:48px}.mq:hover div{animation-play-state:paused}
@keyframes mq{to{transform:translateX(-100%)}}
@media(prefers-reduced-motion:reduce){.mq div{animation:none}}
```
**Image:** none.
**Motion:** the loop itself; keep it to one band per page.
**Goes wrong:** two or three marquees, text that says nothing, speed faster than 20s per loop, content that cannot be paused.

---

# Composing a page from recipes

## Set the rhythm for a multi-section editorial page
Pattern: dense, airy, dense. Dense means many elements, small type, hairlines (recipes 6, 8, 9, 10, 14). Airy means one image or one sentence with 100vh of room (recipes 1, 2, 4, 11, 15). Alternate density when it improves pacing. Keep adjacent sections visually consistent when readers need to compare them. A good default order:
1. Opener (airy, loud): recipe 1, 2, or 3.
2. Orientation (dense): recipe 8 or 9, enough detail that a visitor knows what you sell.
3. Pause (airy): recipe 11 or 17 as a breath.
4. Story or proof (dense): recipe 5, 6, or 10.
5. Color turn (airy, big type): recipe 4 or 16 flip.
6. Practical (dense): recipe 14 with 15.
7. Close (airy, loud): recipe 13.
Add recipe 12 only if the page has 5 or more chapters. Use recipe 7 only when you have 6 or more strong photos.

## Editorial section variation
- **Background:** alternate paper, saturated color, ink, image. No two neighbors share a ground. Plan the sequence before building (for example paper, ink, orange, paper, deep green).
- **Scale:** alternate the largest type: 12vw, then 5vw, then 9vw. Body text size never changes. Increase the scale contrast only if the hierarchy remains legible at narrow widths.
- **Image presence:** cycle full-bleed, none, small, framed, cutout. No more than two photo-led sections in a row, and no section with image and text at equal weight.

## Spacing and grid rules for the whole page
- One 12-column grid, one `--pad`. Break the grid on purpose in 2 to 3 places (an overlap, a bleed, an offset), not everywhere.
- Section padding between `clamp(72px,12vw,176px)` (airy) and `clamp(40px,6vw,88px)` (dense).
- Alignments repeat: if headings start on column 1 in one section and column 7 in another, use only those two starts.
- Use at most two typefaces, one display and one text, plus an optional mono for labels. Use one radius value across the page.

## Optional treatments for editorial pages

Select treatments when they help the audience understand, remember, or act on the content.
For a compact product screen or utility page, prioritize task clarity. Record the reason
for skipping a treatment in the receipt when a reader might otherwise expect it.
- [ ] One full-bleed or edge-to-edge image (recipe 1, 11, or a 12-column bleed).
- [ ] One oversized type moment, at least 10vw or 120px on desktop, that fills a screen.
- [ ] One strong color-contrast section change (dark to light, or paper to saturated), seen from the thumbnail zoom-out.
- [ ] One interaction beyond hover underlines (reveal, pin swap, slider, cursor follow, live status).
- [ ] One detail that only fits this business: the real address as a nav label, the oven temperature, the actual opening hours computed live, a recipe card, a price in the owner's handwriting, a map of the actual street.
- [ ] One real number or fact with a specific figure.
- [ ] One section that has no text at all, only an image.
- [ ] Footer with the wordmark cropped by the edge, or another memorable ending.

## Squint and thumbnail tests
- Zoom to 25 percent: you should see at least 4 distinct color bands and 2 areas of huge type. If it looks like one beige column, add contrast.
- Cover the copy: the page should still show which kind of business it is from images and color alone.
- Look at the mobile 390px view: every recipe has a mobile rule above; confirm the big type is still at least 11vw and images still bleed.

## Quick pairings by business
- Restaurant or bakery: 1, 9, 5, 11, 14, 15, 13 (warm paper, one hot accent, dark footer).
- Studio or agency: 2, 6, 4, 8, 7, 15, 13 (flat saturated ground, mono labels).
- Clinic or consultant: 3, 8, 10, 5, 14, 15 (calm paper, deep green or navy panel).
- Venue, bar, or automotive: 1, 16, 7, 17, 14, 13 (cinematic dark, one amber or red accent).
- Maker or retailer: 3, 9, 4, 10, 11, 15, 13 (cream ground, color tiles, real process).

---
Receipt code: copper-7316
(Copy this exact code into DESIGN_RECEIPT.md next to this file's name. It proves the file was read to the end.)
