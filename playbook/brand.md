# True Economy brand and template rules (the task must follow these on every post)

## Template (fixed, never changes)
- The card is the user's Canva card: black bar with the "E" logo on top, textured greige paper area below (te_paper.py; was plain white until 8 Nov 2026), over a blurred grey topic background in the video.
- NEW UNIFORM TEMPLATE (from 6 Nov 2026, same on every platform): the card is plain white and full width (4K x 0-2160, y 296-3360), black bar with the logo on top, background texture only above and below the card. The chart canvas is 948 x 1300 (the platforms' safe zone; 4K x 132-2028, y 620-3220) and the design, headline included, FILLS it edge to edge (headline touches the top edge, source line the bottom edge, content spans the full width, no empty margins). Render previews with rsvg-convert -w 948 (or -w 1896 for 2x, -w 3792 for 4x).
- Fixed positions (Facebook's feed crops the top and bottom of vertical video): title baseline 1 at y=137 (the headroom above is deliberate), footer takeaway line at y=H-100 (1341), source line at y=H-57 (1384). Left margin x=72, content width 870 (right edge 942). The chart body lives between `Card.top` and `Card.bottom` (H-150).
- `scripts/te_lib.py` builds all of this: Card.title / subtitle / kpi_row / footer / source. Use it for every new card. make_flow.py is the original reference post ("How Nvidia makes money?") and is still used for the How (company) series.
- Pure flat vector: paths only, text outlined, solid colours (no opacity, gradients, images, filters, drop shadows). Must stay sharp when imported into Canva. Groups must be flat (no nested groups except flag clip-paths).
- Title: Charter bold serif, up to 92 px, two lines max, yellow marker (#EDE22E) behind the key word. Subtitle 24 px grey Inter Medium. Footer 30 px Inter Bold, one punchy takeaway sentence. Source line 15 px grey: "Source: <names> · <year/date>" with real middle dots. [29 Nov 2026: superseded: subtitle, footer and all labels are now Lora (textbook type), see feedback.md]

## Colours
- True Economy red #D94437 (negative, loss, danger, "the highlight country/company"), blue #3A6FC4 (primary), light blue #B5CBE6, gold #E8B83A (marker, highlights, "net/keeps"), green #2E8F6C (gains only), navy #1F2F63, plum #9C4A8C, orange #DD7F2E, ink #111111, grey #5A554B (warm); no pale boxes. Tuned palette approved 16 Dec 2026: the full list (light / main / dark, maroon for the darkest heat step) is scripts/te_palette.py; every Shorts card, A-F variation and no-rules draft picks only from it.
- Red must be the exact True Economy red, never orange-ish.

## Style (from the user's stated preferences)
- Clean, professional Vox look. Not childish, not presentation-like. No decorative circles. Flags/icons are fine when they carry meaning.
- Bold type, plenty of white space, a clear hierarchy: ONE big idea per card, readable at phone size (smallest label 15 px, key numbers 26 px+).
- Likes: bar charts with bold values, donut/pie, dot grids ("100 people" style), flow/Sankey, slope charts, ranked lists with flags, comparison splits.
- Centred or evenly balanced layouts; no lopsided empty areas; no blank screens.
- Smooth motion only. No jitter or shake.

## Creative freedom
- Every post should look newly designed for its topic (new chart form, new composition) while the chrome above and the colours/fonts stay identical. Vary: chart type, layout, how the key number is staged, which element is highlighted in red or yellow.
- Never copy the exact layout of the previous post in the log. If the feedback file says the user disliked something, do not repeat it.

## Video (scripts/video_card.py)
- 4K vertical 2160x3840, 30 fps, length = the music loop (6-10 s), seamless loop; the first frame equals the last frame (platforms use the first frame as the thumbnail). The card, title, subtitle, footer and source never move. Only the animation layer moves: money streaks (flow ribbons), pulsing highlights (Card.pulse), or a soft sweep. Register animation through Card.ribbon / Card.pulse or pass anim={...} to Card.save.

## Clarity first (applies to every post; checked in final QA)
Before building, write one line: "the one comparison/idea is ___". Then:
1. Colour logic matches meaning. Things of the same kind get the SAME colour (e.g. bought and sold are both blue; never different shades just for variety). Only the difference, gap or problem is True Economy red. A positive item that reduces a red total is green and carries a short note such as "cuts the gap". Keep each colour's meaning across the whole card.
2. Show relationships on ONE chart, not in separate sections. A derived figure (gap, net, share) is drawn on the same scale, aligned under or over its source, joined by thin dotted guide lines.
3. Build breakdowns as a visible sum: number the steps (1. 2. 3.) and write the arithmetic in the last label (e.g. "$1,260bn − $328bn = the trade deficit"). Direction must be obvious.
4. Labels are for a first-time viewer: plain words with the number in the sentence ("US buys $1,260bn more than it sells"). No labels that only make sense if you already know the topic. Units and year visible.
5. No collisions: check every label against every dotted line, bar and flag in the render; shorten the label or move it so it ends before the line. Do this on the SVG render BEFORE building the video.
6. Final QA question, answered by looking at the frame: "Could a confused viewer explain each section back in one sentence, and see in 3 seconds what is compared and what the gap is?" If not, simplify or relabel and rebuild before queueing.

## Caption limits
- Caption content rules (search words, TikTok description, Instagram send/save call to action, handle @truconomy): feedback.md 2026-12-08 18:45.
- Instagram: at most 5 hashtags in total (caption + firstComment combined). TikTok 3-5. Facebook at most 2 (and every Facebook reel gets a title via assets[0].video.metadata.title plus a ~900-1,300 character news-article caption: see feedback.md). YouTube 3. X/Threads/Bluesky at most 2. LinkedIn at most 3.

## Headline (new, 6 Nov 2026)
- Every headline is on TWO lines, with a black vertical bar (12 px, same black as the logo bar) to its left spanning both lines, and the text indented 38 px from the bar. Card.title(line1, line2, mark) does this; give one string and it splits into two balanced lines automatically. make_mkts.py and make_flow.py already do it.
- The designer (task) must WORD the headline so it reads well across two lines of similar length (about 14-24 characters per line, break at a natural phrase, e.g. "Why the US imports / more than it sells"), never one long line and never a one-word second line unless it is punchy ("money?", "today."). Yellow marker on the single key word or short phrase.

## Motion effects catalogue (what the video layer can do; pick only what helps the data)
- Soft sweep (default): a light diagonal band crosses the card once per loop; use when nothing is focal.
- Flow streaks (Card.ribbon): money-style streaks along Sankey ribbons, for flow charts.
- Pulse (Card.pulse): a gentle lighter flash; legacy, prefer the effects below for a focal block.
- RISING / FALLING CHEVRONS (Card.arrows, built 2026-11-06, user's favourite): many thin white chevrons "^" (or "v") flowing constantly through ONE focal block, random positions, sizes (+-25%) and speeds, fading at the edges, seamless loop. Rules: (1) direction is ONLY up or down, never sideways; (2) use it ONLY when it helps show that the focal quantity has GROWN / is GROWING (direction "up", green block) or has FALLEN / is FALLING (direction "down", red block); (3) never on neutral levels, rankings, shares or decoration; (4) one focal block per card, context items stay still; (5) text on the block goes in group "toplabels" in dark ink. Call: c.arrows(x, y, w, h, n=28, size=13, shape="chevron", direction="up"|"down"). Reference build: scripts/make_post_staircase.py.

- Stock Market Today: tiles flash AND a soft light sweep passes through the green/red price-line fill (no arrows).

- Gain colour (7 Nov, final): teal-green #2E8F6C (focal, WHITE text) + light teal #B5D9CB (context, ink text). Text on any dark fill is white; ink on light fills. Stock Market Today keeps #6CBF3F.

- CARD SURFACE (from 8 Nov 2026, supersedes plain white + film grain): static embossed watercolour-paper texture from scripts/te_paper.py on every card video EXCEPT Stock Market Today (video_card, video_flow; Stock Market Today / video_mkts stays plain white with flat black tab, shadow kept): soft warm greige (237,234,227), crisp fine tooth, uniform from a distance, graphics printed into the paper, whole card sharpened, logo tab = soft black (17,17,17) with a hint of tooth. All static (no per-frame grain). See feedback.md 2026-11-08 PAPER.

- Headline accent: short coloured bar beside line 1 (blue default; red only for loss/miss stories; ink if the chart is mostly blue). Chevrons fade near text via Card.arrows(avoid=...).

- Logo tab (8 Nov 2026): new "E" logo from scripts/assets/te_E.png, coloured/textured as the card paper; black tab ~RGB(23,22,21) warm with paper grain; light-from-above lighting on the card. Stock Market Today keeps its plain white look.

- (9 Nov 2026) Headline = Lora Bold, marker band in gold #E8B83A (replaces all yellow), bar beside headline = black short / tall / none only. See feedback.md 2026-11-09.

- (9 Nov 2026) Paper brightness +6%: BASE paper colour is now (251,248,241) = #FBF8F1 (same warm hue, brighter; was #EDEAE3). Set in scripts/te_paper.py.

- (9 Nov 2026) Motion option: STATION-PATH DIAGRAM with sequenced travelling dots (scripts/video_card_seq.py). Only when the topic is a process/journey of 3 to 6 stages and the movement improves clarity; see feedback.md 'OPTION: ANIMATED STATION-PATH DIAGRAM'. Never forced for variety.

- (10 Nov 2026) How (company) layout: full-width Sankey, segment labels inside the chart on the first ribbon (feedback.md 2026-11-10).

- (20 Nov 2026) CHART STYLE for every bar/line chart Short: one chart, Lora headline + gold marker, centred key with rough squares, value axis with round ticks and dotted warm gridlines, slim bars with straight edges (Card.rough now draws plain rectangles, user 1 Dec 2026), values above bars in Inter Medium, true scale always, static, no gold KPI box. See feedback.md 2026-11-20 and scripts/make_post_chart.py.


- (1 Dec 2026) SOLID LOOK IS THE DEFAULT for every card and Short on every platform: flat cream (user sample #FAF7F0; ink.py SOLID_RGB 251,249,240) background, flat ink, no paper texture (see feedback.md 1 Dec 2026). Stock Market Today unchanged.

- (2 Dec 2026) NEW DEFAULT CARD LOOK "news" for Daily Post and Markets Daily non-stock cards (NOT Stock Market Today, NOT the 5pm schedule): Times-style serif everywhere, plain two-line statement headline with a full-height gold highlight on one key word and no bar, italic subtitle, no gridlines/value axis on value-labelled bars, black True Economy logo bottom right (pulled in for the video, on the edge for the feed pictures). Built into te_lib; full rules in feedback.md 2 Dec 2026.

- (7 Dec 2026) BOTTOM LINE RULE: the footer/takeaway line gives the context needed to read the chart (usual pace, average, previous high) or the
  chart's takeaway in plain words; it never introduces a fact the chart does not show (that goes in the caption). See feedback.md 7 Dec night.

- (8 Dec 2026) LOGO = the "TE lockup" on every series: black TE lettering (assets/te_mark_black.png) + stacked left-aligned "True / Economy"
  in Lora Bold, TE as tall as the word block and raised to centre on the gap between the words. Built into te_logo.py, te_lib.py and
  still_chart.py. Footer variation 1 "source on the line" saved in looks.json footer_variants. See feedback.md 8 Dec 2026.
