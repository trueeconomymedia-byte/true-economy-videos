# User feedback on posted visuals (newest at the bottom). Read this before designing any post and apply every item to all future posts.
- The loss red is #E23B3B ("True Economy red"), not orange-ish.
- Facebook crops the top and bottom of vertical video: keep the title headroom (b1=137) and the source line at H-57.
- First frame must equal the final frame; only the chart animation moves, never the title, footer or source.
- (2026-11-06, trade deficit post) CLARITY FIRST (replaces the earlier colour wording; see brand.md 'Clarity first'): COLOUR LOGIC MATCHES MEANING: things of the same kind get the same colour (bought and sold are BOTH blue); only the difference/gap/problem is True Economy red. Never give related bars different shades for variety. RELATIONSHIPS ON ONE CHART: a derived figure (gap, net, share) is drawn on the same scale, aligned under/over its source and joined by thin dotted guide lines; unconnected separate sections look unrelated. BREAKDOWNS ARE A VISIBLE SUM: number the steps (1. 2. 3.), write the arithmetic in the last label (e.g. "$1,260bn − $328bn = the trade deficit"); a positive item that reduces a red total is green with a short note like "cuts the gap". LABELS FOR A FIRST-TIME VIEWER: plain words with the number in the sentence ("US buys $1,260bn more than it sells"). NO COLLISIONS: check every label against every dotted line and bar in the render; shorten or move the label so it ends before the line. FINAL TEST: could a confused viewer explain each section back in one sentence? If not, simplify or relabel.
- (2026-11-06) INSTAGRAM allows a MAXIMUM of 5 hashtags per post (caption plus first comment combined). Use at most 5 on Instagram, ideally 3-5 of the most relevant; never 6-8.
- (2026-11-06) FACEBOOK REELS: (1) every Facebook reel needs a post TITLE: Buffer has no separate Facebook title field via the API, so set it on the video asset: assets [{"video":{"url":<url>,"metadata":{"title":"<headline>"}}}] (tested: Buffer stores it as the video title). Title = plain-words headline with the key number, under ~90 chars, no hashtags, e.g. "The US bought $932bn more than it sold in 2025: the trade deficit explained". (2) The Facebook caption must be a short NEWS ARTICLE so the viewer also gets a written explanation: a headline line, then 4-6 short paragraphs (what happened with the key numbers, why it matters or the split behind it, one plain-words definition or context, a balanced "so what", a question for comments), ~900-1,300 characters, then a Source line with year, at most 2 hashtags. Only verified numbers from post.json; no advice. This OVERRIDES the earlier "2-3 sentences" Facebook rule.

- 2026-11-06 TEMPLATE CHANGE (wins over any older size in the task prompts): canvas is now 948 x 1300 filling the safe zone edge to edge; plain white full-width card. Ignore '1014' / '2028' / '4056' widths in task prompts: use -w 948 / 1896 / 3792. Scripts already updated; never change the geometry. Backgrounds still vary: new motif and SEED every post (video_card.py, video_mkts.py and video_flow.py all support chips, contours, graph, skyline, halftone, candles, globe as 3rd argument).
- 2026-11-06 YELLOW is now #FFF205 everywhere (headline marker, net-income tiles/ribbons, any yellow). Never use #EDE22E.
- 2026-11-06 HEADLINE: always two lines with the black bar to the left spanning both lines (see brand.md Headline). Applies to every card; word the headline to span two balanced lines.
- (2026-11-06, Markets Daily) RETHINK THE VISUAL EVERY TIME: before building any post (all types, all series), write down 2-3 candidate ways to visualise THIS data (e.g. staircase columns, single gap bar, timeline, ranked list, dot grid, slope) and pick the one that shows the story with the fewest parts. Do not default to the layout of the previous post or to a chart form just because a rule mentions it (e.g. dotted guide lines only when they link two things that truly need linking). Record the chosen form and why in the log "form" field.
- (2026-11-06, Markets Daily) DEFAULT data_surprise / jobs-style layout: "staircase" of 3 numbered columns on one scale (1. the usual pace, 2. what was expected, 3. what actually happened), the beat drawn as a coloured top section of column 3, a one-line strip of extra facts, no dotted guides. Reference build: scripts/make_post_staircase.py.
- (2026-11-06) NEW GAIN GREEN = #6CBF3F (replaces #1FA35C, which looked like the UK government site). Use it for every gain/positive/beat on all cards (te_lib.GREEN and make_mkts.py updated). Text on this green is INK #111111 (not white). On white paper the green is light: for big headline numbers it is fine, never use it for small text.
- (2026-11-06) GREEN PULSE ONLY ON THE FOCAL POINT: a section flashes only when it is THE focal point of the data (e.g. the +100,000 beat). Green used as ordinary colour (a gain tile, a secondary bar, a positive note) stays still. When the focal point does pulse it goes LIGHTER (white overlay via Card.pulse rgb=(255,255,255), ~6 pulses per loop) and returns to base, never darker. Text on it sits in a group named "toplabels" so it stays crisp above the pulse layer. At most one focal element per card pulses.
- (2026-11-06) THE NEW GREEN #6CBF3F applies to ALL True Economy cards and series (Daily Post, Markets Daily, clips graphics). Only the green carries over to the other tasks: the rethink-the-visual rule and the staircase default are for Markets Daily.
- (2026-11-06) BLUES: only TWO blues now. MAIN / DARK blue = #3362CE (all bars, columns, primary fills, blue text) and LIGHT blue = #A4BBE8 (secondary or de-emphasised items, pale fills). They replace #0760F1, #0548B5, #5B9BFF and #8DB8FF everywhere (te_lib, make_flow, make_mkts and both video scripts updated). Use the light blue only where a second shade carries meaning (e.g. earlier/background items); same kind of thing still = same colour. Text on #3362CE is white; text on #A4BBE8 is ink #111111.
- (2026-11-06) LIGHT TONES FOR FOCUS (user likes this; reference = the "US vs UK: Economies in 2026" card, where the lighter shade steers the eye to the main statistic): on every chart, decide whether a light tone adds clarity. Rule of thumb: the FOCAL statistic is drawn in full-strength colour (main blue #3362CE, green #6CBF3F for a beat, red #E23B3B for the gap/problem); supporting, comparison or context items (previous values, forecasts, the other country, background bars) are drawn in the LIGHT tone of their hue: light blue #A4BBE8, or a light tint of green/red made with solid(colour, 0.45) from te_lib. Text on light tones is ink #111111. Use it whenever it helps the viewer see in 3 seconds what to look at; skip it when all items matter equally (e.g. a plain ranking). This refines "same kind = same colour": a lighter shade is allowed only to mark context vs focus, never for variety, and the focal item must also be clear from its label or size. Record in the log "form" field whether light tones were used and why.
- (2026-11-06) STAIRCASE DEFAULT UPDATED: columns 1 (usual pace) and 2 (expected) are light blue #A4BBE8 (context), column 3 (actual) is main blue #3362CE with the beat in green/miss in red on top (focal). Reference: scripts/make_post_staircase.py.
- (2026-11-06) DEPTH IS ENCOURAGED, BUT IT MUST WORK: build depth into charts with tonal layers (full-strength focal element in front, light tints of the same hue for context behind it, the pale box #EEEEEC as the quietest layer), plus size and position. Stay flat vector (no gradients, shadows or opacity). Every tone must have a job you can state in one phrase ("context", "the beat", "the gap"); if a tone has no job, remove it. Depth never beats clarity: no more than 3 tones of one hue on a card, labels stay readable (ink on light tones, white only on #3362CE), and related items still sit on one chart on one scale. SQUINT TEST (final QA, mandatory): make a copy of the frame downscaled to about 120 px wide and greyscale (PIL: im.convert("L").resize((120, h))) and LOOK at it: the focal statistic must still be the darkest/most prominent block and the context must visibly recede. If the focal element is not the first thing seen, or the layers fight each other, simplify (merge tones, lighten the context, enlarge the focal item) and rebuild. When the layered version reads no faster than the flat one, use the flat one.
- (2026-11-06) FOCAL GREEN = FLOWING ARROWS, NOT FLASHING (OVERRIDES any older instruction to flash/pulse a focal element, including the Card.pulse wording in the task prompts): the focal gain block (e.g. the +100,000 beat) shows MANY thin open chevrons "^" (the user's preferred FIRST style, NOT the solid arrow; about 28 on a 300 x 390 block, white at ~55% opacity) flowing constantly UPWARD through it, in RANDOM positions with RANDOM start heights, speeds and sizes (+-25%), fading in at the bottom and out at the top, at flow-chart streak frequency. Use Card.arrows(x, y, w, h, n=28, size=13, shape="chevron") (te_lib) -> video_card.py draws it ("arrow" = solid rounded arrow is available but not preferred); seamless loop. Keep the text on it in group "toplabels" (above the animation). For a loss/gap focal block in red use the same idea with arrows flowing DOWN is NOT yet built: for now red focal blocks stay still (no flashing). Only the focal block animates; light/context items stay still.
- (2026-11-06) Y AXIS ON COLUMN/BAR CHARTS: add a light Y axis on one scale: 3 faint gridlines (#DADAD6, 1.5 px) at round values drawn BEHIND the columns, tiny grey labels (18 px, e.g. "50k") above each line at the left edge, solid ink baseline at 0. Keep the value labels on the bars. Skip the axis only when it would crowd labels (check the render); the staircase script has it built in (group "grid").
- (2026-11-06) JOBS DATA TEMPLATE (use for every future jobs / payrolls / CPI / GDP "number vs expectation" card): scripts/make_post_staircase.py = staircase of 3 numbered columns on one Y scale (1 usual pace, 2 expected, 3 actual), columns 1-2 light blue #A4BBE8, column 3 main blue #3362CE with the beat in green #6CBF3F on top (miss: red #E23B3B and arrows direction "down"), light Y axis (3 gridlines + small labels), value labels above the columns, one-line strip of extra facts, footer takeaway, source line, and the flowing chevrons (28, up for a beat/growth, down for a miss/fall) on the focal block, dark ink text on it. Only adapt numbers, labels and scale; rethink the form first (RETHINK rule) but this is the default.
- (2026-11-06) ARROW DIRECTION RULE: the flowing chevrons only go UP (growth, green) or DOWN (fall, red), never across, and only when the focal block really shows something grown/growing or fallen/falling (details in brand.md "Motion effects catalogue"). Otherwise use no animation on the chart.

## Stock Market Today card: light sweep in the price-fill (user, 7 Nov; replaces the chevrons idea)
- Keep the flashing market tiles exactly as they are.
- The light green/red fill under the S&P line gets a soft diagonal light sweep (white highlight plus a slightly deeper tint trailing it), clipped to the fill, one sweep per ~4.5 s, integer sweeps per loop. No arrows/shapes here: the line already shows direction. Implemented in video_mkts.py arrow_layer() (needs theme.json "base"). Stated exception to the focal-point-only animation rule.
- Stock Market Today, UP day layout: the close label (Close + %) must sit BELOW the dotted previous-close line, never on it. make_mkts.py leaves >=84 units under the dotted line (plot range extends down) and the dotted line is its own "refline" group drawn above the sweep so it stays crisp.
- Stock Market Today: the green/red tint fills ONLY the gap between the price line and the dotted previous-close line (it stops on the dotted line, never below it). The sweep mask follows the same shape (theme.json "base" = dotted line y). Close label sits below the line/dotted line on both up and down days.

## NEW GREEN FAMILY (user, 7 Nov) - replaces #6CBF3F everywhere EXCEPT Stock Market Today
- Dark gain green #4A9A51 (focal / the beat; dark ink #111111 text, contrast 5.4:1) and light gain green #A5CCAD (context / de-emphasised positive items; dark ink text). te_lib.py: GREEN, GREEN_L.
- Stock Market Today keeps #6CBF3F (make_mkts.py / video_mkts.py have their own constants): user says it is already optimal. Do NOT change it.
- Positive story: use the green family (light green context, dark green focal), e.g. staircase columns 1-2 light green, column 3 base light green, beat dark green with the white chevrons. Negative/miss story: light blue context + red #E23B3B focal. Neutral: the two blues.
- #6CBF3F is retired for everything except Stock Market Today (QA must accept #4A9A51 / #A5CCAD, not flag them).

## FINAL GREEN (user, 7 Nov) - supersedes the #4A9A51 / #A5CCAD pair above
- Gain/positive family is now TEAL-GREEN: dark #249972 (focal / the beat) and light #B2DCCE (context / de-emphasised positive items). te_lib.py GREEN and GREEN_L. The user chose it after comparing options against the blues and red; it sits well with #3362CE.
- TEXT ON DARK FILLS IS WHITE (user: "white text on a chart looks better"): white on dark teal #249972 (contrast 3.6:1, so keep it large and semibold/bold: 23 px or more), white on main blue #3362CE, white on red #E23B3B for focal numbers. Dark ink #111111 stays on the LIGHT fills (light teal, light blue, yellow) and for small text on white.
- Stock Market Today still keeps #6CBF3F (unchanged, already optimal). #4A9A51, #A5CCAD, #29A35C, #6CBF3F (outside Stock Market Today) are retired.
- Positive story = light teal context + dark teal focal with white chevrons; miss = light blue context + red focal with falling chevrons; neutral = the two blues.

## FILM GRAIN "A2" (user, 7 Nov) - default on every card video made with video_card.py (Markets Daily non-stock cards + Daily Post)
- A fine film grain (about 2 px at 1896 px card width, amplitude 10) sits over the WHITE card area (not the black logo bar), refreshing 15x/s like real film. Built into video_card.py, ON by default (env GRAIN=0 turns it off). Do not remove it or call it a defect in QA; it is intentional. Text stays crisp.
- It makes videos bigger (about 30 MB for an 8 s 4K loop at crf 24): fine for Buffer/GitHub (limit 100 MB per file); if a file ever exceeds 90 MB re-encode at a higher crf.
- Stock Market Today (video_mkts.py) keeps its own paper texture and is not changed.

## HEADLINE ACCENT BAR (user, 7 Nov) - replaces the full-height black bar beside the title on all non-stock cards
- The bar beside the headline is now SHORT (first line only, 12 px wide) and coloured, because a tall black bar looked too official/government. te_lib Card.title(..., accent="blue"|"red"|"ink"); make_flow.py (how_company) uses blue. Default = main blue #3362CE.
- Choose the accent for what adds most to the design: blue by default (works with teal/green, light blue and neutral cards). Use RED only when the story itself is a loss/miss/problem (red is the brand's "gap/problem" colour, so a red accent on a neutral card would signal alarm that is not there). Use INK (black) when the chart is mostly blue so the accent does not blend in.
- The Stock Market Today card keeps its own title bar for now (pending the user's call).

## CHEVRONS vs TEXT (user, 7 Nov)
- Card.arrows(..., avoid=[(x,y,w,h)]): pass the text box of every label sitting on the animated block so chevrons fade to ~10% near the text and never clutter it (the staircase template does this for "+100,000 / above the forecast").

## HEADLINE: BAR OR NO BAR (user, 7 Nov) - both are approved looks, choose per card
- Card.title(..., accent="blue"|"red"|"ink"|"none"). "none" = no bar, headline flush left on the chart's left edge (slightly larger).
- Choose per card for the best overall design (record the choice in the log "form" field): use "none" when the chart has a hard flush-left edge (columns, bars, ranked lists, tables: the headline then lines up with the chart edge); use a short bar ("blue" default, "red" only for a loss/miss story, "ink" if the chart is mostly blue) when the left side is airy or irregular (donuts, slopes, flows, maps, timelines) or the card is text-led. Do not alternate just for variety; do not use the tall black bar again.

## Stock Market Today: NO film grain (user, 7 Nov)
- The user tried A2 grain on Stock Market Today and chose NOT to use it there. video_mkts.py keeps GRAIN default 0 (off); never turn it on for this card. All other card videos keep A2 grain.
- 2026-11-07 FETCHING (wins over any older wording in the task prompts): scheduled runs have nobody to approve permission prompts. Call WebFetch DIRECTLY from the main session. NEVER delegate page fetching to helper agents / the Agent tool (their permission prompts time out: "permission request was not answered in time" killed the 7 Nov Daily Post). Remove "read pages with the Agent tool" from your plan. If a WebFetch is denied or times out, do not retry more than once, do not use curl/other routes, switch to a DIFFERENT official host for the same figure, then WebSearch in extended mode, then move to the next fallback series/candidate (FALLBACK RULE in the prompt). Preferred official hosts (plain pages/APIs): US: bls.gov, bea.gov, federalreserve.gov, census.gov, fred.stlouisfed.org, treasury.gov; UK: ons.gov.uk, bankofengland.co.uk; global: imf.org, worldbank.org (api.worldbank.org/v2/country/USA;GBR/indicator/<code>?format=json), oecd.org, sec.gov. For us_vs_uk, if the hosts for one country fail, do NOT stop: switch series.
- 2026-11-07 HOW FETCHING ACTUALLY WORKS (found by testing; wins over older wording): WebFetch only opens URLs that (a) were returned by a WebSearch result in the SAME session or (b) the user gave. A URL typed from memory is refused ("URL_NOT_ON_ALLOWLIST") or triggers a permission request nobody can answer. So ALWAYS: 1) WebSearch with allowed_domains set to the official host (e.g. ["bls.gov"], ["ons.gov.uk"], ["bankofengland.co.uk"], ["federalreserve.gov"], ["bea.gov"]) and a query naming the release; 2) WebFetch the exact result URL it returned (for example https://www.bls.gov/news.release/cpi.htm worked this way: US CPI 3.7% for Sep 2026); 3) repeat for the second source. If the WebFetch tool is not in your tool list, load it first with ToolSearch (query "select:WebFetch"); if it still does not exist, say so in the final message. The shell cannot reach these sites; never try curl. If a page's text is truncated, call WebFetch again with the offset it gives.
- 2026-11-07 FALLBACKS ARE MANDATORY: a failed research step for the planned series must NEVER end the run. Move to the next fallback series immediately (series.json `fallbacks`), using the search-then-fetch method above; stop only after every series has genuinely been attempted, and the final message must list each attempt and why it failed.
- 2026-11-07 CORRECTION (newest, overrides the two fetching entries above): scheduled sessions have NO direct WebFetch tool. The route that WORKED (6 Nov Markets Daily read bls.gov and Yahoo Finance this way) is the Agent tool with subagent_type "web-fetch": give it the exact page URLs and ask for the specific figures/quotes. USE IT. Best practice: WebSearch first (allowed_domains = the official host), then pass the URLs the search returned to the web-fetch agent (URLs typed from memory may be refused). Run several fetches in parallel, ask each for the exact numbers with the release date, and get a second source for every figure. Retry a failed fetch once with a different URL from the search results, then fall back to the next series (FALLBACK RULE). Still never use curl.

- (2026-11-07, user, reference card "US vs UK: Economies in 2026") US vs UK ONLY: every US vs UK card uses the CENTRAL-AXIS (diverging) layout: thin black vertical axis in the middle, US bar growing left in main blue, UK bar growing right in True Economy red, the better side (lower for inflation/unemployment/rates when stated "lower is better"; higher for growth/stocks) in full strength and the other side in its light tint (light blue / red at 45%), neutral rows both full strength; values outside each bar, "US"/"UK" inside the bars next to the axis (white on strong, ink on light), a centred header per measure with a grey one-line sub-label (period, "lower is better"), and a pale verdict box under each row. Reference build: scripts/make_post_us_uk_axis.py. This applies ONLY to us_vs_uk. It is NOT a rule for country_vs_country or other comparisons: those keep choosing the best form for the data (the user likes the diverging look in general, so use it where it explains the data best, but it is not mandatory). Record "central-axis" in the log form field when used.
- (2026-11-07, user) NO SWEEP: remove the shiny blue light band that sweeps across the card. Static cards (no focal animation) now get NO animation layer at all: background texture and film grain still move, the chart does not. video_card.py no longer adds the default sweep (SWEEP=1 env would restore it; never set it). Ribbon streaks (flows), the chevrons (grown/fallen focal block) and pulses stay as before. Applies to every card video (Daily Post and Markets Daily non-stock cards). Stock Market Today keeps its own price-fill sweep (unchanged, separate user decision).
- (2026-11-07, user) YELLOW IS #EDE22E AGAIN (the old yellow). It replaces #FFF205 everywhere (headline marker, net-income tiles/ribbons, any yellow); te_lib YEL, make_flow, make_mkts and the video scripts are updated. #FFF205 is retired (older entries above that name it are superseded; newest wins).
- (2026-11-07, user) HIGHLIGHTED NUMBER = ITALIC, NOT BOLD: when the headline's yellow-highlighted bit is a number (e.g. 2026, 3.7%, $1.2tn), ONLY that highlighted number is set in regular-weight Charter ITALIC; the rest of the headline stays Charter bold. Text highlights (words) stay bold. Built into te_lib Card.title (detects numeric marks automatically, font "ci"); make_flow/make_mkts highlight words so are unchanged.
- 2026-11-07 CARD SHADOW (user approved, applies to every Shorts video of Daily Post and Markets Daily, incl. Stock Market Today): the white card is lifted off the background by a static soft shadow above and below it plus a thin contact shadow at the card edges. It is built into video_card.py, video_mkts.py and video_flow.py (SHADOW). Never remove it; nothing moves. Check in QA that the background strips are slightly darker next to the card and fade away from it.

## 2026-11-08 PAPER CARD SURFACE (user approved; WINS over every older "plain white", "film grain A2" and "Stock Market Today: NO film grain" entry and over any task-prompt wording about grain or a white card)
- The card surface is now a STATIC textured paper made by scripts/te_paper.py, imported by video_card.py, video_flow.py and video_mkts.py. It applies to every Shorts video of Daily Post and Markets Daily, including Stock Market Today. Nothing to configure: do not set GRAIN=1, never re-add per-frame film grain (it shimmered after each platform re-encoded the video).
- Look: warm light greige (237,234,227) with a crisp embossed watercolour-paper tooth, uniform from a distance (no blotches or dark flecks), text/bars/boxes printed into the paper (they take its light and shade and drop out slightly on the high points), whole white-card area sharpened (unsharp mask), logo tab = soft black (17,17,17) with a hint of the paper tooth, logo blended in (no black box). The animated overlays (chevrons, flashes) stay smooth.
- QA: the paper texture and the textured tab are INTENTIONAL, not defects; flag only if text becomes hard to read, the card is cut off, or the tab/logo is missing.
- Files stay big (about 20 MB for 10 s on video_card, about 3 MB on video_mkts crf 24); if a file is over 90 MB re-encode with a higher crf.
- If you ever fetch scripts by curl instead of cloning, also fetch scripts/te_paper.py (all three video scripts import it). Copy all scripts together (cp scripts/*.py) so te_paper.py sits next to them; it also works under python3 -I.
- Tunables (env, leave default): PAPER_K 0.72, PAPER_MIX 0.55, PAPER_SHARP 1.0.
- The headline bar, headline layout, shadow above/below the card, yellow #FFF205 and all colours are unchanged.

## 2026-11-08 EXCEPTION: STOCK MARKET TODAY STAYS PLAIN WHITE (user; WINS over the 2026-11-08 PAPER entry for this series only)
- Stock Market Today (video_mkts.py, Markets Daily stock_market card) uses the PLAIN WHITE card: no paper texture on the card, no texture/ink effect on its elements, no sharpening, flat black logo tab. Keep the soft static shadow above and below the card so it looks raised. Never turn the paper on for this series; video_mkts.py does not import te_paper.py.
- The paper surface (te_paper.py) applies to every other card video: video_card.py (Daily Post, Markets Daily non-stock cards) and video_flow.py (How X makes money).
- Film grain stays retired everywhere (GRAIN default 0); the Stock Market Today card has no grain either.
- QA for Stock Market Today: expect a clean white card, not paper.

## 2026-11-08 BRAIN (data-driven improvement loop; see playbook/brain/README.md)
- LOGGING: when you append your line to log.jsonl (Daily Post) or markets_log.jsonl (Markets Daily), add "post_ids": {"<platform>": "<Buffer post id from create_post>", ...} and "caption_style": {"tiktok_hook": "number|question|name|other", "chars": {"tiktok": n, "instagram": n, "facebook": n}} so every post can be tied to its series. (The weekly brain also maps posts without them, but this is more reliable.)
- CAPTIONS: before writing captions read playbook/brain/guidance.md and apply its AUTO guidance (soft, data-backed). Hard limits in brand.md and feedback.md (hashtag caps, Facebook title/length, no financial advice, accuracy) always win over it.
- ROUTING: before creating each platform's Buffer post read playbook/brain/routing.json. If the series (Daily Post series id; for Markets Daily "markets_daily" or "stock_market_today") is listed under skip_platforms for that platform, do NOT post it there (the user approved that data-backed change) and say so in the final message. An empty list means post everywhere as normal.
- The brain never changes template, colours, verification standards or hashtag limits. Series/rotation/platform changes happen only after the user approves them (decisions are appended here as BRAIN DECISION entries).

## 2026-11-08 NEW LOGO TAB + LIGHTING (user-approved; overrides older wording)
- Logo tab for Daily Post, Markets Daily (non-stock cards) and How-X-makes-money: NEW serif "E" logo (scripts/assets/te_E.png), same position/size as the old logo, cut from the card's own paper (same greige colour + tooth) — done by Paper.stamp_logo. Do not paste the old LOGO_B64 logo.
- Tab black matches the reference (~RGB 23,22,21, slightly warm, paper-tooth grain) — Paper.bar.
- Light from above (static): soft top-bright gradient, slight side falloff, thin darker lip on card bottom edge, bright top edge (Paper.lit); longer soft shadow below the card and a tight line above (Paper.lit_shadow). All baked in; nothing moves.
- Stock Market Today is unchanged: plain white card, flat black tab, old logo, original shadow (video_mkts.py not touched).

## 2026-11-09 HEADLINE FONT, MARKER, BAR OPTIONS, GOLD (user-approved; overrides older wording about blue/red/ink accent bars, Charter and yellow)
- Headline font is now LORA BOLD (scripts/assets/Lora-Bold.ttf; highlighted numbers use Lora Italic regular weight). Applied in te_lib, make_flow, make_mkts.
- Highlight is a MARKER BAND across the lower part of the word (about 40% of the line height, starting a quarter of the font size above the baseline), behind the text, 6 px wider each side, small rounded corners; not a full box.
- YELLOW IS RETIRED. The one gold is #FACB3A (the user's reference). Use it for the headline marker, the highlighted KPI box and any yellow fill. Old #FFF205 / #EDE22E are no longer used. (Chart-icon stars/diamonds are separate and unchanged.)
- BAR BESIDE THE HEADLINE: only THREE options, always BLACK (INK): "short" = short one-line bar beside line 1 (default), "tall" = bar spanning both lines, "none" = no bar (headline flush left). No blue/red/ink-coloured bars any more; legacy values map to "short". Card.title(..., accent="short"|"tall"|"none"). Choose per card for the best design and record it in the log "form" field.
- Stock Market Today keeps its tall black bar (make_mkts) but gets Lora Bold and the gold marker.

## 2026-11-09 KPI BOXES (user-approved)
- NO pale/grey boxes on the paper cards (they looked cold and washed out). KPI figures sit straight on the paper; ONLY the highlighted KPI keeps a gold (#FACB3A) box with black text. KPI sub-labels use the deeper blue #2A4FA8. Applied in te_lib.kpi_row and make_flow.
- Same principle for any other pale/grey fill on paper cards (verdict boxes, panels): no cool grey; use no fill, or a warm tone from the paper family, never #EEEEEC.

## 2026-11-09 NO PALE PANELS (user: "none")
- On the paper cards there are NO pale/grey boxes, panels or rules behind verdicts, notes or KPI figures. Verdict lines (US vs UK), note strips and KPI figures sit straight on the paper. The only filled box is the gold highlighted KPI.
- Grey text is a warm dark grey #5A554B (te_lib GREY); gridlines are warm #CFC8B8. Never use cool greys (#EEEEEC, #DADAD6, #555555) on the paper cards.

## 2026-11-09 NEW DEFAULT COLOUR PALETTE (user: "that looks great, save as default"). OVERRIDES every older hex in this file (#3362CE, #A4BBE8, #E23B3B, #EDE22E/#FFF205, #2A4FA8)
- Blue (primary) #3F82D4 | light blue #B3CDEC | deeper blue (small blue text/labels) #2A62AE
- Red ("True Economy red") #D94437 | light red = red at 45% (te_lib solid)
- Gold #FACB3A (headline marker, highlighted KPI box, any yellow)
- Teal-green #249972 (focal gain, white text) | light teal #B2DCCE | Stock Market Today keeps its own green #6CBF3F
- Ink/text #111111 (headline #1C1A18 printed) | warm grey text #5A554B | gridlines #CFC8B8
- Paper greige (237,234,227) = #EDEAE3 | tab black ~#171615 (RGB 23,22,21) | logo "E" = paper colour
- White text on blue/red/green bars. Full strength = winner/focal, light tint = other side.
The scripts already use these values (te_lib, make_flow, make_mkts, video_card, video_flow). Wherever older entries above quote an old hex, use the value here.

## 2026-11-09 MORE CREATIVE, ANIMATED DATA-FLOW (user, on the national debt card; static bar sections felt dull)
- User: "there must be a more creative eye catching way to portray this data", then named the style: ANIMATED FLOWCHART / PROCESS DIAGRAM, "dots move along the connecting lines and different sections animate in sequence" (motion graphics with animated data flow).
- For explainers about money moving (debt, deficits, taxes, budgets, supply chains) prefer a flow diagram (Sankey/process ribbons) over stacked bars. Animate with sequenced dots: scripts/video_card_seq.py (use instead of video_card.py). Flow entries get an 8th element [a,b] = window of the loop (fractions) in which dots travel along that ribbon; pulse entries get an 8th element window too (two soft white flashes). Nothing animates at t=0 or at the end, so first frame = last frame. Pass the lists via c.save(path, anim={"flow":[...],"pulse":[...]}) and draw ribbons with c.ribbon(..., animate=False). Reference build: the 9 Nov national-debt-flow post (make_post3 pattern: light-tint ribbons, full-colour node bars, labels in group "toplabels").
- Sequence order = the story order (sources first, then the combine step, then outputs, then the consequence).
- Other creative options the user is open to: analogy visuals (household x100 million, credit-card balance), but the animated flow was the one they named.

## 2026-11-09 HEADLINE TOP CLIPPING FIX
- Lora Bold ascenders (h, l, d, b, i-dot, $ sign) are taller than Charter's were and were clipped at the top edge of the chart canvas. The headline baseline now drops just enough (te_lib/make_flow/make_mkts: b1 = max(66, ceil(size x 0.76) + 3), or x 0.84 when the headline contains "$"). Everything below shifts down by the same few px. Check the top of every headline in the render: no letter may touch or cross the canvas top.

## 2026-11-09 PAPER BRIGHTNESS +6% (user-approved)
- Card paper BASE is now (251,248,241) #FBF8F1: same warm greige hue, brighter so the card stands out. Tab black, logo, palette unchanged. The logo E is cut from the paper, so it brightens with it. Applies to Daily Post, Markets Daily and How-X-makes-money (te_paper). Stock Market Today stays plain white.

## 2026-11-09 STOCK MARKET TODAY IS EXCLUDED FROM THE NEW STYLE (user)
- The Stock Market Today card/video (make_mkts.py, video_mkts.py, fetch_mkts.py) keeps ITS OWN style and none of the 9 Nov changes: plain white card, flat black tab, old logo, Charter headline, its own colours (red #E23B3B, blue #3362CE, green #6CBF3F, yellow marker #EDE22E), original shadow, no paper texture, no lighting. Do not apply the new palette, Lora headline, gold marker, +6% paper, new logo or KPI rules to it.

## 2026-11-09 OPTION: ANIMATED STATION-PATH DIAGRAM (user-approved style; use ONLY when it makes the short clearer)
- WHAT IT IS: icon circles ("stations", flat white icon in a blue / red / ink circle) joined by thin dotted arrows with arrowheads. A big number and a plain-words label sit at every station. In the video, dots travel along each dotted path in story order and each station flashes softly when the money reaches it. Where flows combine or split, write the sum (e.g. "$6.3tn + $1.1tn = $7.4tn"). Original True Economy design: never copy another brand's chart, icons or colours.
- USE IT WHEN (all of these should be true): (1) the story is a PROCESS or JOURNEY with a clear order, where money, goods, power or cause-and-effect passes through 3 to 6 stages (e.g. how debt builds, where tax goes, how a bank makes money, how a company earns, how inflation reaches prices, how a rate rise moves through the economy); (2) the order of the steps is the explanation, so seeing the movement helps a first-time viewer; (3) every stage can carry one number or one short plain-words label that is verified.
- DO NOT USE IT WHEN: the story is a comparison, ranking, share, trend over time or single big number (use bars, split comparison, dot grid, line, ranked list, US-vs-UK central axis, staircase etc.); there is no real sequence (dots would be decoration); it would need more than about 6 stations or crossing paths (too busy: choose a Sankey or a simpler form); or a static bar or grid is clearer. Never choose it just for variety or because it was used recently: pick it only if it is genuinely the clearest form for THIS topic, and say why in the log "form" field (and say why not if you considered it and rejected it).
- CLARITY RULES: clearest and most obvious first, but never oversimplified (keep a station if removing it would make the story misleading). One colour meaning across the card (blue = normal money in or out, red = borrowed / debt / loss / the problem, ink = the central hub). Labels must not touch dotted paths or arrowheads (check in the render). Smallest text 17 px, key numbers 46 px or larger.
- BUILD: scripts/make_post_path.py is the reference (stations, bezier dotted paths with arrowheads, icons drawn from flat shapes in group "toplabels"); render the video with scripts/video_card_seq.py (not video_card.py). Animation spec passed to c.save(path, anim={"paths":[{"pts","rgb","win":[a,b],"n"}], "pulse":[[x,y,w,h,[255,255,255],None,r,[a,b]]]}); windows are fractions of the loop and follow the story order; keep nothing animating at t=0 and at the very end so the first frame equals the last frame. Everything else (paper card, Lora headline, gold marker, palette, footer, source, QA) is unchanged.
- QA FOR THIS FORM: look at 6 or more frames across the loop: dots stay on their paths, stations flash in order, no label or dot hides text, the arrows point the way the money moves, numbers add up on screen.

## 2026-11-09 MAIN BLUE CHANGED TO #3670D0 (overrides #3F82D4 everywhere above)
- The user compared #3F82D4, an in-between #3670D0 and the older #3362CE on the national debt card with the paper texture and chose the in-between: MAIN BLUE IS NOW #3670D0 (RGB 54,112,208). Reason: richer and more premium on the paper, better white-text contrast, balances the red.
- UNCHANGED: light blue stays #B3CDEC (secondary / context), deep blue #2A62AE for small blue text, red #D94437, gold #FACB3A, teal-green #249972 / #B2DCCE, ink and the black logo tab / black hub circles. Wherever older entries say main blue #3F82D4 (or #3362CE), use #3670D0. Stock Market Today keeps its own colours (#3362CE) and is not changed.

## 2026-11-09 LIGHT BLUE CHANGED TO #B3C9ED (overrides #B3CDEC everywhere above)
- Secondary / light blue is now #B3C9ED (same lightness as before, hue matched to the new main blue #3670D0; chosen from four options on the textured card). Wherever older entries say light blue #B3CDEC (or #A4BBE8), use #B3C9ED. Main blue #3670D0, deep blue #2A62AE (small text), red, gold and teals unchanged. Stock Market Today unchanged.

## 2026-11-09 STOCK MARKET TODAY: BIG NUMBER = MONEY, AND SIX MARKETS (user, after the 9 Nov post)
- The big headline number on the Stock Market Today card must be the DOLLAR amount the S&P 500 gained or lost that day, like the 5 Nov card ("-$2.9 trillion wiped off the S&P 500 in a single day"), never points. Compute it as S&P 500 total market cap x the day's % move (cap e.g. stockanalysis.com/list/sp-500-stocks/, Total Market Cap, ~$67T on 9 Nov) and prefer a published figure (MarketWatch, Reuters, Bloomberg) when one exists; round to 0.1 trillion, write "about"/"estimated" in the source line when it is derived.
- The "Around the world" grid must show SIX markets (Nasdaq, Dow, FTSE 100, Nikkei 225, Kospi, Hang Seng) as on the 5 Nov card. fetch_mkts.py was fixed on 9 Nov: Yahoo's daily bar for Asia can be None on the day, so it now falls back to the 5-minute meta price vs previousClose. If a market truly had no session (holiday) leave it out; never ship fewer than 5 tiles because of a fetch glitch: check the 5m fallback first.

## 2026-11-10 NEW SHORTS FRAME (user's own pick, version A, chosen 10 Nov over Claude's refined one; OVERRIDES every older entry about the background video, the moving background, the card shadow above/below, the logo tab/lighting, and the lip at the card edges) - Daily Post and Markets Daily cards ONLY, NOT Stock Market Today
- The moving topic background is RETIRED for these Shorts. video_card.py, video_flow.py and video_card_seq.py now use scripts/te_frame.py (static, identical every frame): full-bleed paper around the card. The 3rd argument (chips / contours / ... / photo) and SEED no longer change what the frame looks like; still pass something (e.g. chips) so the command is unchanged. Do NOT add a moving background, film grain, a coloured background or a bottom bar.
- What it draws: (1) darker, slightly faded neutral-greige back paper above the banner and below the card (about 7.5% darker than the card paper, fading about 12% toward the frame edges; never tinted); (2) the black banner is PRINTED on the paper: paper tooth and tiny specks show through the ink, slightly uneven top and bottom edges, ink pooling just inside the edge, the E knocked out of the ink (shows paper) and sitting 5 px right of the old logo position; (3) the banner top is the top edge of the sheet: a very small bright torn-paper rim and a tight soft shadow on the back paper above it; (4) the card's bottom is a straight sheet edge with a fine smooth deckle (not fibery), a hairline light fringe and a soft shadow on the back paper below it.
- The card, banner and chart geometry NEVER move (banner 296-474, card bottom 3360). Do not change te_frame.py constants, and do not call the rough/printed edges a defect in QA: they are intentional.
- Stock Market Today (make_mkts.py / video_mkts.py) is EXCLUDED: it keeps its own plain white card, flat black tab and soft shadow. te_frame.py is never imported by those two files.
- QA: after rendering, look at the frame: banner top edge with its tiny white rim, E knocked out inside the banner, straight deckled bottom edge with shadow, no moving background.

## 2026-11-10 HOW (COMPANY) MAKES MONEY: LAYOUT UPDATE (user: "Perfect", on the Microsoft card; applies to every future how_company post)
- The Sankey SPANS THE FULL CARD WIDTH: first column starts flush at the left margin (x=0, in line with the headline, subtitle, footer and source), the six columns are evenly spaced out to the right edge. No empty strip on the left.
- The SEGMENT LABELS (value + name, e.g. "$76.8B Agents and Infra") sit INSIDE the chart, left-aligned on their own first-column ribbon (value in deep blue #2A62AE 24 px bold, name ink 16 px semibold), not to the left of the bars. Keep segment names short (max about 2 lines, e.g. "Devices and / Consumer") so they fit the ribbon; a very thin segment (under ~70 px tall at k=6.2) needs a one-line label or merging into "Other".
- Labels for the long company names: the net-income label reads "Profit kept" when the company name is 9+ characters (it otherwise touches the gold bar).
- Already built into scripts/make_flow.py (changed 10 Nov). Never reintroduce the old left label column. Use scripts/video_flow.py for the video (reads <svg>.ribbons.json written next to the SVG).
- Source line wording: use the real basis (e.g. "Source: Microsoft Q1 FY2027 earnings release, 28 Oct 2026 · GAAP"); do not write "SEC filing basis" unless the numbers were read from the filing.

- 10 Nov 2026 CLIP SCHEDULER: landscape clips (wider than tall, any kind of video) are turned into 9:16 Shorts with scripts/landscape_to_short.py (unchanged, approved look) before scheduling; vertical clips are scheduled as they are. See playbook/clips.md.
- 10 Nov 2026 CLIP SCHEDULER: every posted clip gets the best frame of the whole video laid over its first 0.2 s (scripts/cover_frame.py) so it becomes the thumbnail; same slot, no size/position change, title stays as the hook. See playbook/clips.md.

- 10 Nov 2026 SHORTS FRAME TOP EDGE (user-approved, now the default for Daily Post, Markets Daily and every new-style card; NOT Stock Market Today): the black banner's TOP edge is a clean printed ink edge identical to its bottom edge. The white torn rim and the shadow halo above the banner are removed; the faded back paper above the banner stays exactly as before. Implemented in scripts/te_frame.py (no change to banner/card positions, E, paper or bottom edge). Stock Market Today keeps its own plain white style (make_mkts.py / video_mkts.py never import te_frame).

## 2026-11-11 COUNTRY VS COUNTRY: "COUNTRY DUEL" LAYOUT IS THE STANDARD (user: "much better for this series, save this for future versions of this specific series"; applies to country_vs_country ONLY, not us_vs_uk or other series)
- Build every country_vs_country card with scripts/make_post_duel.py + a data json (example: scripts/duel_examples/india-vs-china-2026.json): `python3 -I /tmp/make_post_duel.py data.json /mnt/user-data/outputs/<slug>.svg`, then video_card.py as usual.
- SPLIT SCREEN: country A left half, country B right half, flag + name header row. Each measure = one row of two vertical columns on a shared baseline and shared scale (rows numbered 1, 2, 3...).
- SIZE rows (GDP etc.): both columns main blue; the smaller one gets a DASHED RED OUTLINE up to the bigger column's height = the gap, with "gap to <country>" + the gap value in red inside; the smaller country's value sits just above its own blue block.
- RATE rows (growth etc.): winner teal #249972 with white chevrons, other light teal #B2DCCE with teal chevrons; every chevron makes the same number of passes per loop (arrows(..., cycles=2)) so the taller column's chevrons move faster: ARROW SPEED = THE RATE (row note "arrow speed = growth rate"). Negative rates: red column, chevrons falling.
- LEVEL rows (per-capita income, inflation, debt...): winner main blue, other light blue, static.
- EVERYTHING IS VISIBLE AT FRAME 0 (no numbers appear or move); the only motion is the chevrons.
- HEADLINE HOOK: a CATCH-UP figure when GDP + growth are verified: years for the smaller economy to match the bigger at current growth rates, n = ln(GDP_big/GDP_small) / ln((1+g_small)/(1+g_big)), computed in code, rounded to whole years, with the year it lands (e.g. "India grows faster, but needs 69 years to catch up"; KPI small line "... would match China around 2095"). Always label it illustrative in the source line ("catch-up is illustrative: both keep 2026 growth, exchange rates fixed"). If the smaller economy grows SLOWER, say it never catches up at these rates instead.
- WORDING: a gap between two growth rates is in PERCENTAGE POINTS ("India grows 2.5 percentage points faster"), never "2.5% faster" (that would be a relative change; the user agreed).
- Gold KPI box at the bottom: big line = the rate gap in percentage points, small line = the catch-up year. Headline accent "none" was used on the first card; the bar option is still chosen per card.
- Add more rows (per-capita, inflation, unemployment, debt) only when each figure is verified on two sources for the same year; the row heights share the space automatically (size rows 1.35x).
- te_lib.Card.arrows gained an optional `cycles=` argument and video_card.py honours it (fixed passes per loop); older cards are unchanged.
## 2026-11-11 CLIP SHORTS: SPOKEN CAPTIONS (user chose style B)
- Landscape -> Short titles have NO gold marker any more (pass "" as the gold-words argument). Gold appears only in the spoken captions under the video, on one key word/number per phrase.
- Captions: Inter Bold, ink, one centred line just below the video, short 2-5 word phrases synced to the voice (scripts/transcribe.py + scripts/captions.py; rules in clips.md "Spoken captions under the video"). Must stay inside every platform's safe zone.

## 2026-11-11 CLIP SHORTS: TIKTOK ONLY + YOUTUBE COPY FOR THE USER
- Clip Shorts go to TikTok only via Buffer (no Facebook, no Instagram). The run sends the user the posted video file and a thumbnail JPG with a ready-to-paste YouTube title, description and hashtags to upload by hand (see clips.md "Platforms").

## 13 Nov 2026 - ribbon/alluvial layering
- On bump/alluvial (wave) cards the RED focal ribbon must sit BEHIND the other ribbons: order the `series` dict with the red country first so it is drawn first.
- The red ribbon KEEPS its flow bits. They must be hidden wherever a blue ribbon covers it and the blue flow bits must draw on top of them. Set `c.anim["red_behind"] = True` before `c.save(...)`; video_card.py then masks the red streaks by the non-red ribbons and composites blue streaks above.

## 2026-11-14 WHO OWNS: FUNNEL FORM (user, iterated; approved "Nice")
- For ownership / "who is left" breakdowns the user prefers a FUNNEL: one continuous funnel split into LEVEL horizontal sections of different colours, only the outside edge curves (smooth single curve, never wobbly); section widths = amount remaining. Pastel fills (op 0.6) with constant vertical money streaks in the full colour (same look as the Sankey streaks); streaks stay off label text. Labels large and dark. No black bar beside the headline (accent none) and no extra solid caps. Script: scripts/make_post_funnel9.py + scripts/video_card_vflow.py.

## 2026-11-17 HOW (COMPANY): MORE IN-DEPTH FLOW (user: "more in depth flow chart" on the Meta card, then "Nice, update the buffer")
- The user prefers a more detailed Sankey for how_company: split the running costs into their reported lines (R&D, marketing and sales, G&A) and pull out any big one-off item as its own highlighted ribbon (Meta's $9.9B legal charge), and split revenue by reported segment where verified. Use scripts/make_flow_detail.py (make_flow.py plus `opex_parts` [{name,value,hot}] and optional `note`; data example in post JSON). Add a one-line note above the footer when a one-off item matters (e.g. profit without the charge). Every split line must be verified in the release text.
- (17 Nov, user) how_company: drop the black bar beside the headline; headline flush left (post JSON "accent":"none" in make_flow.py / make_flow_detail.py).

## 2026-11-18 WEB RESEARCH WITHOUT APPROVAL PROMPTS (user: "my scheduled tasks always need approval")
- Scheduled runs are unattended, so a WebFetch that needs approval stalls the run. WebFetch only accepts, without
  asking, URLs that ALREADY APPEARED in this run: in a WebSearch result or in a page fetched earlier in the run. A URL
  typed from memory or built by editing a known URL's path (e.g. changing a FRED series id or a date in a link) can
  trigger an approval prompt.
- So: ALWAYS WebSearch first and fetch only URLs exactly as they appear in the search results (or links found on a
  page you fetched). To reach a specific page (a FRED series, an ONS release, a company's results page), search for
  it by name ("FRED MSPUS median sales price of houses sold", "ONS consumer price inflation October 2026") and fetch
  the result URL. Never hand-build or edit a URL.
- If the page you need is not in the results, search again with different words (WebSearch mode "extended" if
  standard is thin), or use another source that is. Prefer the search result snippet plus a fetched page from the
  results over guessing a link.
- Never use curl/wget/python requests from the shell for research pages (the shell is limited to an allowlist and is
  refused); only the hosting checks on raw.githubusercontent.com use curl.

## 2026-11-18 WAVE SERIES: STANDARD LAYOUT v2 (user iterated on the population card, approved "Perfect" / "Nice"; applies to every future wave post)
Reference build: scripts/make_post_wave2.py (card) + scripts/video_card_wide.py (video). Start from these, change only the data and wording. Do NOT use Card.alluvial defaults for this series any more.
- STORY: lead with the story people care about (the biggest players swapping places, e.g. India overtaking China), never an obscure country just because it has the biggest growth multiple. The focal country must be one of the biggest ribbons.
- COLUMNS: two time columns only (then vs now). No middle column.
- COLOURS: exactly as the 13 Nov China GDP card: focal country True Economy red, its main rival main blue, all other countries light blue. Red ribbon drawn first so it sits BEHIND (anim red_behind = True).
- RIBBON STYLE: every ribbon pastel (op 0.6) with solid node bars (16 wide) at both ends, and flow streaks on EVERY ribbon. Never solid ribbons (same-colour streaks vanish on them). Streak density is 1.35x the old default (already set in video_card_wide.py).
- ACCURACY: node heights = value x ONE scale for both columns; ribbons start and end exactly on their nodes; keep the assert at the end of the script. Each label must sit level with its own node (no label drifting to another node).
- STACKS: both columns are stacked blocks, largest on top, 5 px gaps, BOTTOM-aligned (the smaller/earlier column sits on the bottom edge). In the smaller column widen a gap only as far as needed for one label line per node (pitch about 22 px). No leader lines, no brackets, no "N other countries" grouping.
- LABELS: small, one line each (rivals 20-22 px name, others 16 px; values 15-17 px). Right side: the VALUE goes INSIDE the ribbon end (dark ink on the pastel, bold, 26 px for the two rivals, 17 px others, group "toplabels"), flag + name outside. Left side order from the chart outward: value, flag, name. Never put country names inside the chart. Draw real flags for every country (flag() helper in make_post_wave2.py has ID, PK, NG, BD, ET; add any new one the same way), never grey code discs.
- WIDTH: stretch the chart so the two rivals' labels touch the safe-zone edges (x=0 and x=948); longer names may run slightly past the safe zone onto the card paper (user gave permission). This needs video_card_wide.py (draws 66 units either side of the safe zone); the card position/template is unchanged. Export PNG/PDF with viewBox "-66 0 1080 1300".
- HEADLINE + SUBTITLE (user's final choice 18 Nov, approved "Nice" and "Yes, save as the wave standard"): the title block sits TOP-LEFT and the chart RISES BESIDE IT. Headline on two lines, flush left, no black bar, about 76 px, worded as a plain question the chart answers, with MORE words on the top line and the short highlighted phrase alone on the second line ("Which country has the / most people?", gold marker on "most people"). Subtitle = two SHORT grey lines (22 px) under line 2, each no wider than line 2 ("Today's 10 biggest countries," / "1950 vs 2026 · ribbon width = people"). The tall (later) column is on the right, so the chart starts just under headline line 1 (its year heading sits right of line 2), using the paper the short second line and subtitle leave empty; check in the render that no ribbon or year heading touches the headline or subtitle. Column year headings sit directly above their own stack.
- NO EXTRAS: no gold KPI box, no big callout numbers in the empty space, no extra verdict text. The chart should be as large as possible; open paper above the smaller stack is fine.
- FOOTER: one sentence with the two rivals' change in plain numbers ("India added 1.13bn people; China added 869m").
- QA before queueing: compare a frame against the reference video videos/wave-most-people-v4-2026-11-18.mp4 (same ribbon pastel colours, streaks on all ribbons, layout as above).

## 2026-11-20 TRUE ECONOMY CHART STYLE: STANDARD FOR EVERY BAR OR LINE CHART SHORT (user iterated on the UK vs France card, approved "Nice", "save this barchart style"; WINS over older chart-layout entries, incl. the 11 Nov Country Duel layout for country_vs_country)
Reference build: scripts/make_post_chart.py (+ Card.rough in te_lib). Reference video: videos/country_vs_country-uk-vs-france-chart-2026-11-20.mp4. Applies to ANY Daily Post Short that shows bars or lines (any series). The FORM can change with the data (grouped bars, single bars, horizontal bars, line chart, slope, any axis that reads best), but keep this look:
- ONE chart per card, filling the card area; the chart is the busiest thing on the card. No second panel, no separate KPI section.
- HEADLINE: the usual Lora Bold two-line headline with the gold half-height marker (Card.title, accent per card) + grey subtitle. (The user tried a centred Tinos chart title and chose the old headline.)
- KEY (when there are 2+ colours): one centred line under the subtitle; small square per colour (about 26 units) drawn with Card.rough, label Inter Medium about 30 units, about 90 units between items.
- AXIS: black baseline (4 units), thin warm-grey value axis (#5A554B, 2 units), round tick values in Inter Bold warm grey (#5A554B) e.g. "$0 ... $5tn", dotted warm gridlines (#CFC8B8, dash "2 9"). Axis figures are wanted (the user asked to drop them once, then approved the style sheet's axis).
- BARS: slim (about half their slot, clear gaps), flat palette colour, drawn with Card.rough (option "A Subtle": faint hand-printed waver on every edge, flat top; the user compared 4 levels and chose A). Apply the same to key squares. Lines: about 6 units thick, flat colour, solid dot on the last point with its value beside it in the line's colour.
- VALUES sit just outside the bar (above it) in Inter Medium, all the same size (about 36 units); pick out what matters by COLOUR, never by size. Category labels: the FLAG is centred exactly under the FIRST bar of each group (e.g. the country's main blue bar) and the name (Inter Medium about 32) follows to the right of the flag; never centre the flag+name pair or put it between bars (user 20 Nov).
- SCALE HONESTY: every bar on one axis is drawn to that axis's true scale, even when it becomes a thin sliver (user chose "keep true scale" for France's 0.4% growth bar, 20 Nov). Never inflate a small bar; if it is tiny, its value label marks it.
- NO extras: no gold KPI box, no gap boxes or dashed gap outlines, no pale panels, no annotation unless it is really needed (at most two, Inter Medium sentence case, thin 2-unit black leader line, no box; the user removed the "sliver" note on this card). Wording must be plain and neutral.
- COLOUR = MEANING: red #D94437 losses/costs/falls, teal-green #249972 growth/money in/rises, main blue #3670D0 neutral or main series, gold #FACB3A one special item (as a data colour), light warm grey #C4BFB6 old/inactive/comparison data, ink #111111 titles and baseline, warm grey #5A554B axes/ticks/sources. Showing change: move the data or use a pale ghost bar with a dotted outline at the old value, not a second chart.
- MOTION: the chart is STATIC (render with video_card.py as usual; no draw-on, no flashing, no chevrons on these charts). The user tried an axis draw-on and a soft flash and rejected both for this style. First frame = last frame.
- Source line on every real number (Card.source), footer takeaway (Card.footer).

## 2026-11-21 NO FILM GRAIN OR SPARKLE INSIDE BARS (user tried sparkle specks and soft grain on the home-sales card, then said "drop the film grain and drop it as an option")
- Bars stay plain solid colour. Do not add grain, sparkle or twinkle inside bars, and do not offer them as an option. Bar charts follow the 20 Nov chart style (static).
- Colour scheme the user liked on this card: blue = good/steady, red = bad, last period in light blue (#B3C9ED). Not yet made a standing rule (user gave no preference when asked).

## 2026-11-22 NEW DEFAULT CARD LOOK: ANIMATED-SHORTS PAPER BACKGROUND, NO BANNER, NO CUT-PAPER EDGE (user, wins over every older look rule above and over the task prompts)
- For Daily Post and the non-stock Markets Daily cards (central_bank, data_surprise, markets_move) the video now uses the SAME background as the Animated Shorts: the True Economy card paper full frame, placed unchanged, with the printed-ink finish on the chart. NO black banner / logo tab, NO cut-paper (torn rim / deckle) edge, NO shadow, NO topic background motif. Only the chart canvas (948x1300 design, headline included) sits on the paper, in the same place as before.
- Nothing changes in the commands: `python3 -I video_card.py <svg> <raw.mp4> <bg>` now runs scripts/video_card_flat.py (the third argument and SEED are ignored). Animations (ribbon streaks, chevrons, pulses) work as before. Skip the background-motif choice (log "bg": "flat paper").
- QA for these cards: the full-frame paper with its fine texture is intentional; there must be NO banner/tab, NO torn edge, NO shadow and NO topic motif. Everything else in the QA list is unchanged (title, numbers, colours, no clipping, first = last frame).
- SWITCH BACK: playbook/style.json -> "daily_card_style": "legacy" (or env CARD_STYLE=legacy) restores the previous look (banner + cut paper + topic background) via scripts/video_card_legacy.py, which is the saved copy of the old renderer. Default is "flat".
- NOT affected: Stock Market Today (video_mkts.py, plain white card). Still on the previous look for now: video_flow.py (How X makes money) and video_card_seq.py (station-path cards) until the user asks to convert them.
- Music: the track ES_BLACKWATER - STRLGHT 2 is excluded from the loop rotation (user dislikes it; usable=false in loops_index.json).
- Detail-first (user liked 22 Nov): for how_business-type cards prefer per-entity detail from the source's own tables (e.g. all 20 clubs) over a generic flow, and always show the profit/loss line; thin edge bars (about 14 px) and wide ribbons on Sankey charts.

## 2026-11-23 SERIES RANKING DECIDES THE DAILY POST SERIES (user: "post more of what works and less of what doesn't"; approved incl. shorter gaps)
- Daily Post STEP 2 changes: FIRST run `python3 /tmp/tev/scripts/daily_plan.py` (after the clone). If it prints "ranking_on": true, its `order` REPLACES the 4-week rotation and the `fallbacks` order in series.json: work down `order` and post the first series that is `allowed`, has `slots_left` > 0 and has a fully verified topic today. A series with `slots_left` = 0 is used only if none above it can be verified. If it prints "ranking_on": false, use the rotation as before.
- Gaps: the plan already applies each series' gap, shortened for series the ranking gives more slots (never under 2 days, never the same series two days running). Do not re-apply the longer gap_days from series.json on top.
- UNCHANGED topic rules: how_company only with a genuinely newer reported quarter; trend only if truly trending and verifiable; no topic repeated within 56 days; no company repeated until a newer quarter; the monthly us_vs_uk Saturday special still takes its day; two-source verification; never an unverified number. If a series in `order` cannot meet its topic rule today, move to the next one.
- The slots come from the weekly brain (playbook/brain/ranking.json; rules in playbook/brain/README.md). Never edit that file or the slots from the Daily Post task. Resting, scrapping, relaunching or adding a series needs the user's yes.
- Final message: say the series' rank group, score and slots (e.g. "new, score 90, 4 of 6 slots left") and, if the first series in the order was not used, which it was and why.

## 2026-11-26 WHERE DOES THE TAX GO?: JELLYFISH FLOW IS THE DEFAULT (user iterated on the US tax-dollar card: "looks cool", then "too complex", approved the simple version: "use this style as the default. It can have more layers going down if it helps paint the picture")
- Form: top-to-bottom flow (scripts/make_post_jelly.py). Narrow bell at the top (sources, e.g. $1.00 of tax in teal + 37¢ borrowed in red) merges into one total bar ($1.37 spent), then ribbons fan out wider and further apart going down, ending in nodes with a big value and a short name (plus one grey sub-line) underneath. Reference video: videos/where_tax_goes-tax-dollar-jelly-2026-11-26.mp4.
- ONE unit on the chart (cents/pence per $1/£1 of tax); totals in trillions/billions go in the subtitle only. ONE idea. No KPI table (the chart is the hero), no numbered step tags, no equation band (both tried and judged too complex).
- Colour per output group (main blue, light blue, gold, graphite #3B3A38, warm grey #C4BFB6); money in teal #249972; borrowing/deficit red #D94437. Pastel ribbons with dark edge bars (Meta money-flow style). Streaks flow down every ribbon (anim "vflow", now built into video_card_flat.py; run video_card.py as usual).
- Extra layers going down (groups -> items) are allowed when they paint a clearer picture; keep about 5 outputs per layer so labels stay big; check the cents add up at every layer.

## 2026-11-27 WEALTH AND INEQUALITY (wealth_gap): CLEAR TITLE + EVERY CHART PART NAMED (user: "Nice ... remember this only for this specific series"; applies to wealth_gap ONLY, not other series)
Reference build: videos/wealth_gap-top1-vs-bottom90-v2-2026-11-27.mp4 (make_post.py in that run; two 100% stacked columns).
- Title states the finding in plain words naming who is compared (e.g. "The richest 1% of US households own more than the bottom 90%"); say "richest"/"poorest", not "top"/"bottom half" jargon; subtitle says what the numbers are (share of all US household wealth owned by each group, quarter).
- Name every group directly on the chart (no colour key): left column = the people/households split into named groups (richest first), right column = their share of the total, with column headings and a small grey line saying what 100% means; dotted guide lines join the same boundaries.
- Add brackets with a plain label when the headline compares two totals (e.g. "Richest 1% alone" vs "Bottom 90% together = 31.1%").
- Keep: true scale, poorest group in red, static, flat paper look. Captions use the same wording (richest / poorest).
## PAUSE UNTIL NEXT VIDEO'S CLIPS (user, 27 Nov 2026: "don't post any clips until I give you clips from my next video; only start actively scheduling when my next clips come in")
- HOLD: the nightclub documentary clips (clips 1-9, added 2026-11-25) are finished with: clip 1 posted 26 Nov, clip 2 scheduled 27 Nov 13:37 UK. Do NOT schedule any other clip already in clips_index.json with "added" on or before 2026-11-27, and do not reuse posted clips.
- Only clips added to clips_index.json with "added" AFTER 2026-11-27 (the user's next video) are eligible. If there are none, this run: do housekeeping (Step 2: move sent clips to posted/) and then STOP SILENTLY (no Buffer posts, no messages).
- When new clips appear, resume the normal rules (weekly target, day choice, times) with the new documentary only.

## 2026-11-28 EXPANDED PALETTE + COUNTRY COLOURS (user, Daily Post, biggest_companies "US vs China+Germany+Japan" card; applies to all future cards)
- The user first asked for the three parts of a stacked column to be different colours (not two blues), then suggested colouring each country by its own colour (China red, US blue, Germany gold, Japan light red tint), then said: "you can expand the palette if it improves the visual" and "yes" to making that standing: future cards MAY use extra colours beyond the approved palette when it makes the chart clearer, as long as they work well with the current palette (flat, same warm paper feel, no neon/clashing hues; keep the core blues/red/teal/gold/greys as the base).
- When items are countries or companies, colouring each by its own flag/brand colour is allowed and encouraged for stacked parts or parallel bars; never give two neighbouring parts the same or near-same hue (e.g. main blue next to light blue reads as two blues).
- Red #D94437 for a loss/problem still keeps that meaning on charts where red marks a gap; when red is used as a country colour (e.g. China) make sure no other element on that card is red for a "problem" meaning.
- Text: white on dark fills, ink #111111 on light fills (unchanged).
- Reference: videos/biggest_companies-us-vs-three-v5-2026-11-28.mp4 (US blue, China red, Germany gold, Japan light red #EFA9A3).

## 2026-11-28 COLOUR LABEL ON EVERY VIDEO (user: some Facebook reels showed far too bright or dull and grey)
- Cause found: our video files carried no colour label, so Facebook guessed per upload (some reels were treated as HDR). Every renderer (video_card*.py, video_flow.py, video_mkts.py, the animated ink_pipe) now converts with the BT.709 matrix and writes the label (bt709, limited range). Never remove those ffmpeg options.
- ALL video tasks (Daily Post, Markets Daily, Stock Market Today, Animated Shorts): after the LAST ffmpeg step and before copying the file into videos/, run `python3 /tmp/tev/scripts/color_tag.py <final mp4>` (it prints ok or LABELLED and fixes a missing label without re-encoding). QA must also confirm with ffprobe that the hosted file shows color_space=bt709, color_transfer=bt709, color_primaries=bt709, color_range=tv. If it does not, do not post; fix it first.
- Any extra ffmpeg re-encode you add must keep the label (add `-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv`).

## 2026-11-28 DAILY CARDS ARE NOW DELIVERED AT 1080x1920 (user approved: Facebook shrank the 4K files and made the paper texture coarse and blotchy)
- The card renderers behind `video_card.py` (flat, flatwide, vflow, seq, wide, legacy) and `video_flow.py` still draw at 2160x3840 but now WRITE 1080x1920 (clean Lanczos downscale, BT.709 label). This applies to Daily Post and to Markets Daily non-stock cards. This entry REPLACES every "2160x3840" check in the task prompts for these cards: QA must expect 1080x1920 h264 30 fps. Stock Market Today (video_mkts.py) is unchanged and stays 2160x3840.
- Final re-encode for these cards: use `-crf 18` (not 24): `ffmpeg -y -i <raw> -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a copy -movflags +faststart <final>`, then `python3 /tmp/tev/scripts/color_tag.py <final>`. The file name may keep its usual ending. A 1080p file is small, so the higher quality costs nothing and gives the platforms a cleaner source.
- QA frames: look at them at full size (1080 wide); the paper grain should look fine and even, like the Animated Shorts.
- To go back to 4K set env OUT_H=3840 when running video_card.py (only if the user asks).

## 2026-11-29 DAILY CARD SIZE IS 1440x2560 (user: 1080x1920 did not look sharp enough; trying in between 4K and 1080). This REPLACES the size in the 28 Nov entry above.
- The card renderers behind `video_card.py` and `video_flow.py` now write 1440x2560. QA for Daily Post and Markets Daily non-stock cards must expect 1440x2560 h264 30 fps (not 2160x3840, not 1080x1920). Everything else in the 28 Nov entries stands: final re-encode at `-crf 18`, then `python3 /tmp/tev/scripts/color_tag.py <final>`, labels bt709/tv. Stock Market Today stays 2160x3840. Env OUT_H=3840 or 1920 changes the size only if the user asks.

## 2026-11-29 TEXTBOOK TYPE IS THE DEFAULT (user approved: "the font changes work"; applies to Daily Post cards, Markets Daily non-stock cards, money-flow cards and ALL Animated Shorts series; NOT Stock Market Today)
- Every piece of text is now Lora (the headline serif), for an old-textbook feel: labels, values, KPIs, footer takeaway in Lora Bold/SemiBold; grey subtitles, source lines and small medium-weight notes in Lora ITALIC. Inter is retired on these cards. Layout, sizes, colours and paper are unchanged.
- Built in: scripts/te_lib.py (TE_TYPE default "textbook"), scripts/make_flow.py and make_flow_detail.py, and the five animated templates (*_short/*.html: Lora everywhere, weight-500 text italic). Do not reintroduce Inter. TE_TYPE=inter restores the old labels only if the user asks.
- Do NOT add rules/lines under column headings or "Fig. 1" figure labels (user tried them and rejected them).
- QA: text must look like Lora (serif); flag any sans-serif label as a defect, except on Stock Market Today, which keeps its own style (make_mkts.py / video_mkts.py, untouched).

## 2026-11-29 SMOOTHER PAPER (user chose option B of 4): default background for Daily Post, Markets Daily non-stock cards and ALL Animated Shorts; NOT Stock Market Today
- assets_public/True-Economy_card-paper_*.png now hold the smoothed paper: same colour and tooth pattern, texture relief reduced to 72% (paper = blur10 + 0.72 x (paper - blur10)). The pre-smoothing files are kept as *_before-smoothing.png (use only if the user asks to go back).
- The renderers (video_card_flat*.py, anim_shared/ink.py) pick it up automatically; never re-sharpen or re-texture the paper. QA: the finer, calmer grain is intentional, not a defect.

## 2026-11-29 FUNNEL SERIES KEEPS THE OLD FONTS (user: "for this specific series we need to go back to the old fonts used before")
- EXCEPTION to the 29 Nov "textbook type" entry, for the funnel Animated Shorts series ONLY: titles in Lora Bold, every label, value, money-bar counter and the source line in Inter (weights 800/600/500, no italics), exactly as before 29 Nov. scripts/funnel_short/funnel.html is restored to that version.
- All other animated series (howbig, thennow, h2h, hundred), Daily Post and money-flow cards keep textbook type (Lora everywhere). QA for the funnel: the labels must look like Inter (sans-serif); that is correct for this series.

## 2026-11-29 WAVE SERIES: LABELS SMALL, STACKED, INSIDE THE SAFE ZONE, RIBBONS AS WIDE AS POSSIBLE (user iterated on the oil-producers card, approved "Nice" and "YES" to making it the standard; WINS over the label and width bullets of the 18 Nov wave layout v2, everything else in v2 stays)
Reference build: scripts/make_post_wave4_oil.py (start from this for every future wave card). Reference video: videos/wave-oil-producers-v4-2026-11-29.mp4.
- LABELS: every country name is ONE small size (Lora Bold 16), the two rivals included; flags radius 9 for all. No bigger rival labels. Outside the chart there is only flag + name on BOTH sides.
- VALUES INSIDE THE CHART ON BOTH SIDES (user, 29 Nov follow-up): the earlier-year values sit inside the ribbon starts just right of the left nodes, mirroring the later-year values inside the ribbon ends (ink, bold, 26 for the two rivals, 17 for the rest, group "toplabels"). This frees the left label column so the chart extends further left.
- LONG NAMES are stacked on two lines (e.g. "Saudi / Arabia") instead of widening the label column.
- SAFE ZONE: all labels stay inside x 0-948 (the headline and source-line edges). Nothing runs onto the paper margin (this replaces the 18 Nov permission for longer names to run past the safe zone).
- WIDTH: the label columns are exactly as wide as their longest (stacked) label, and the ribbons fill all the width that is left.
- FLAGS: draw each country's real flag as closely as the small size allows (e.g. Saudi Arabia = green with the white script as short strokes and the white sword with hilt), never just bars or a grey disc.

## 2026-11-29 (evening) DAILY CARD SIZE IS BACK TO 4K, 2160x3840 (user: 1440 looked worse; the brightness problem was the missing colour label, not the size). This REPLACES the size in the two entries above.
- The card renderers behind `video_card.py` and `video_flow.py` write 2160x3840 again. QA for Daily Post and Markets Daily cards must expect 2160x3840 h264 30 fps.
- KEEP from the 28 Nov entries: the BT.709 colour label on every file (never remove the colour options), the final re-encode at `-crf 18` (use a higher crf only if the file is over 90 MB), then `python3 /tmp/tev/scripts/color_tag.py <final>`, and the ffprobe check for bt709 / tv.
- Animated Shorts are NOT affected by this entry: they stay at 1440x2560 (animated.md section 0b3).

## 2026-11-29 "PROFIT PER HOUR" (howbig) IS RESTED (user decision, backed by Buffer data: ranking score 41, lowest Instagram views and shortest watch time of the animated series)
- registry.json status "paused" and playbook/brain/series_state.json "rested": it gets no slots and is never posted. Its renderer, rules and idea bank are kept. Bring it back only if the user asks (status "trial" + `python3 scripts/brain_decide.py unrest howbig`).
- The 17:00 schedule is now called "True Economy 5pm Daily Post" (user, 29 Nov): it will take still chart cards and other series as well as the animated ones.

## 2026-11-29 FOUR STILL CHART SERIES ADDED TO THE 5PM DAILY POST + EXPANDED PALETTE IN te_lib (user approved the example cards)
- onevsrest, bycountry, worldshares, longview: rules in playbook/animated/stills.md, builder scripts/still_chart.py, 10-12 s looping card videos. They post ONLY in the 17:00 slot; the 7:30pm Daily Post does not use these four series.
- te_lib.py now has NAVY, PLUM, ORANGE, ROSE, OLIVE, TAUPE, SAND, RED_L next to the base colours (user: "expand my colour palette to work for a larger range of colours used in such charts"). Any card may use them when a chart has many parts; base blue / red / gold / teal stay the base; "rest / other" is taupe or sand, never a cool grey.
- The 7:30pm Daily Post must not repeat a subject one of these still cards covered in the last 14 days (and the reverse).

## 29 Nov 2026 (late) - STILL CHART SERIES: clean print finish, long view without "rest", what fits each series
- User chose option C for the four still chart series (onevsrest, bycountry, worldshares, longview): almost flat colour and crisp
  text that still sits on the paper. Built into still_chart.py ("ink_clean": 1 in the .anim.json; anim_shared/ink.py `clean`).
  Every other series keeps the standard printed-ink finish.
- longview has no "rest of world" layer ("partial": true). stills.md section 3b says what data fits each series.

## 30 Nov 2026 - OUTPUT SIZE for new series: 4K
- User: the four still chart series and every future series added to the schedules are 4K (2160x3840). Existing animated
  series (funnel, thennow, h2h, hundred) stay 1440x2560 until the user says otherwise. Rule: animated.md section 0b3a.

## 30 Nov 2026 - STILL CHART COLOURS: main palette first
- User on the first Country-by-country card (navy / orange / purple): "this seems to use a complete different palette".
  Every still chart now uses blue, red, teal and gold first; the extra colours only from the 5th part on. Enforced in
  still_chart.py; rule in stills.md section 2 point 4.

## (superseded by the 1080x1920 entry below) 2026-11-30 FACEBOOK GETS A 1440x2560 COPY (user: the 4K card posted 30 Nov 19:30 showed the brightness problem on Facebook only; the file itself was correct: bt709/tv labels, paper at Y=227)
- Applies to EVERY task that posts a 4K card video to Facebook (Daily Post at any slot, Markets Daily non-stock cards, Stock Market Today too: Facebook only, the 4K file is unchanged for the other platforms).
- After the final 4K mp4 is ready and labelled: `python3 /tmp/tev/scripts/fb_copy.py <final>.mp4 <same name>-fb.mp4` (must print "ok"). Copy BOTH into videos/ (the -fb file next to the main one), push, verify both raw URLs (200/206).
- In create_post for the FACEBOOK channel use the -fb.mp4 URL; TikTok, Instagram and YouTube keep the 4K URL. Log "fb_file" in the log line. Keep the -fb files under the same 14-per-series pruning as the main files.
- Animated Shorts are already 1440x2560 and need no copy.
- Final message: say "Facebook got the 1440 copy". If the user still sees the problem on Facebook, the next step is to try 1080x1920 for Facebook (OUT size argument), not to change the colour labels.

## (superseded by the SOLID entry below) 2026-11-30 (later) EVERY FACEBOOK POST USES 1080x1920 (user: "all Facebook ones need to be the recommended size for Facebook but don't change it for the other social medias"). REPLACES the 1440 entry above.
- Applies to EVERY task that posts video to Facebook: Daily Post (all slots), Markets Daily (incl. Stock Market Today, Facebook copy only), ALL Animated Shorts series (they render 1440x2560), the Clip Scheduler (any clip not already 1080 wide).
- After the final mp4 is ready and labelled: `python3 /tmp/tev/scripts/fb_copy.py <final>.mp4 <same name>-fb.mp4` (must print "ok": 1080 wide, bt709/tv labels). Host it next to the main file, verify its raw URL (200/206), and use the -fb URL ONLY in the Facebook create_post. TikTok, Instagram and YouTube keep the original file and size unchanged. Log "fb_file". Prune -fb files with their main files. Final message: "Facebook got the 1080 copy".

## 2026-11-30 PAPER WARMTH FIXED (user: today's 4K posts looked slightly greenish vs the 29 Nov oil wave post, "which is my default")
- Cause: at 4K the RGB->YUV conversion skipped resizing and rounded the paper's red component down (Cr 129 vs 130 on the 1440 oil post). Fix: the paper PNGs now carry +2 red (backups *_before-warm.png) and every renderer (video_card*.py, video_flow.py, anim_shared/ink_pipe.py) converts with accurate rounding (flags accurate_rnd+full_chroma_int+full_chroma_inp). Every size now gives the oil post's look (paper Y~227-228, Cb~125, Cr~130). Never remove those flags. Stock Market Today (video_mkts.py) untouched.

## 2026-11-30 FACEBOOK GETS A SOLID VERSION (user: the textured 1080 copy still looked wrong on Facebook; chose solid colours on a solid background "for Facebook posts only"). REPLACES the two Facebook entries above.
- FACEBOOK ONLY. TikTok, Instagram and YouTube keep the normal textured file, size and look, unchanged.
- The Facebook video = the same card/animation with a flat #FAF6F0 background and flat ink (no paper texture, no printed-ink speckle, no sharpening), 1080x1920, bt709/tv labels. Layout, fonts, colours and animation are identical.
- CARD VIDEOS (Daily Post 19:30 all series incl. money-flow "How X makes money", Markets Daily non-stock cards, 5pm still series): after the main video, run with the SAME env as the main render (LOOP_LEN, AUDIO, SEED): `python3 /tmp/tev/scripts/fb_solid.py <chart>.svg <final name>-fb.mp4` (must end with "ok"). Money-flow cards also go through it (it uses video_card_flat.py, which animates the flow ribbons).
- ANIMATED SHORTS (5pm: funnel, thennow, h2h, hundred): render the series a second time with env `TE_SOLID=1 TE_OUT_W=1080` into a separate OUTDIR (same data.json and slug), then `python3 /tmp/tev/scripts/fb_copy.py <that SLUG-auto.mp4> <final name>-fb.mp4` (must print "ok").
- STOCK MARKET TODAY (plain white already) and CLIP SCHEDULER videos (real footage): no solid version; Facebook gets `python3 /tmp/tev/scripts/fb_copy.py <final>.mp4 <name>-fb.mp4` (1080 copy) only.
- Host the -fb file next to the main file, verify its raw URL (200/206), use the -fb URL ONLY in the Facebook create_post; log "fb_file"; prune -fb files with their main files. QA: LOOK at one frame of the -fb file (flat background, nothing missing). Final message: "Facebook got the solid 1080 version".

## 1 Dec 2026 - STILL CHART CARDS: style v2, "the chart is the hero" (replaces the QA wording in the 5pm task prompt)
- User-approved restyle of the four still chart series (onevsrest, bycountry, worldshares, longview), built into still_chart.py:
  small Times-style title with NO gold marker, True Economy logo circle top right, no flags, small labels, stacked right-hand
  labels on area charts, event labels centred over their lines, bar rows spaced apart with the colours touching inside a row,
  one-line key aligned over the bars, colours = the main palette placed by meaning. Full rule: playbook/animated/stills.md
  "Card style v2".
- QA for a still card therefore checks: small two-line title WITHOUT a gold marker, logo circle top right and not touching the
  title, no flags, nothing clipped or colliding. A missing marker or missing flags is CORRECT, never a reason to fail or rebuild.

## 1 Dec 2026 (01:15) - STILL CHART CARDS stay NON-ANIMATED
- User tried two animations on the area charts (flow bits inside the layers; a travelling year line with live shares) and
  rejected both: "let's just keep it as none animated for now". The four still chart series are a still chart with looping
  music, nothing moving. Do not add an animation to them unless the user asks. "Rest / other" stays solid taupe (user tried a
  dotted outline, cream and brown: "the original one worked best").

## 1 Dec 2026 - STILL CARDS GO OUT AS PICTURES ON INSTAGRAM AND FACEBOOK (user rule; changes the Buffer step of EVERY task)
User: "do what it's normally doing but if there's no motion in the video it should use a still image instead and crop it to the
optimal Instagram/Facebook size and post it as an image there instead of a reel." Approved 1 Dec 2026 ("Yes let's do it").
- Applies to EVERY task and series: 5pm Daily Post (the four still chart series and anything else that does not move), Daily
  Post 19:30 (every card with no animation), Markets Daily and Stock Market Today. Nothing else about the run changes: make,
  check, label and host the video exactly as before (the video is still needed for TikTok and for the user's YouTube upload).
- After the final video (and its Facebook "-fb" copy) are ready, test each one:
    `python3 /tmp/tev/scripts/feed_image.py <final>.mp4 <final name>-ig.jpg`        (Instagram: from the main video)
    `python3 /tmp/tev/scripts/feed_image.py <final name>-fb.mp4 <final name>-fb.jpg`  (Facebook: from the -fb solid/1080 copy)
  It prints `STILL ok 1080x1350 ...` (exit 0) = the video never moves and the 4:5 picture was written; `MOTION ...` (exit 2) =
  something moves; `OUTSIDE ...` (exit 3) = still, but the 4:5 crop would cut content off. Never force it, never crop by hand.
- STILL (exit 0): LOOK at the jpg (title, chart, footer and source all inside, nothing cut). Host it next to the video
  (`videos/<same name>-ig.jpg`, `-fb.jpg`; same commit, same pruning as the video; raw URL must answer 200/206). Then:
    INSTAGRAM  create_post assets [{"image":{"url":<-ig.jpg url>,"metadata":{"altText":"<one sentence saying what the chart shows, with the main figure>"}}}],
               metadata.instagram {"type":"post","shouldShareToFeed":true}; same caption rules as before (at most 5 hashtags).
    FACEBOOK   create_post assets [{"image":{"url":<-fb.jpg url>,"metadata":{"altText":"<same sentence>"}}}],
               metadata.facebook {"type":"post"}; the same long news-article caption (a picture post has no reel title).
    TIKTOK     unchanged: the video, as always. YOUTUBE: unchanged (the user uploads the video by hand).
- MOTION or OUTSIDE (exit 2 or 3), or the script fails: post the video as a reel on Instagram and Facebook exactly as before.
- Log `"ig_image"` and `"fb_image"` (file names, or null) in the task's log line, and say in the final message whether Instagram
  and Facebook got a picture or a reel. The weekly Brain compares picture posts with reels (caption feature "posted as a PICTURE").
- TikTok stays video on purpose (user agreed): its views come from the looping video with music.

## 1 Dec 2026 - STILL CHARTS: CLOSEST PALETTE COLOUR FOR WHAT EACH PART SHOWS (user)
- User on the China coal "One vs the rest" card (China drawn blue): "I think China should be red ... in future choose the closest
  color in my palette that best represents what it's covering". Fixed in still_chart.py (each part's nearest True Economy colour
  from MEANING always enters the card's set; a single focus layer included). Rule: stills.md "Card style v2" > CLOSEST COLOUR.
  QA every still card for colour meaning; add a missing country or thing to MEANING (palette colours only) before rendering.

## 1 Dec 2026 - STILL CHARTS: CHART CENTRED, NO EMPTY LEFT MARGIN (user)
- User on the China coal card: "too much space to the left can it be centred". One vs the rest now puts its axis numbers at the
  card's left edge so the chart spans the full width like the title and footer. Rule: stills.md "CENTRED CHART".

## 1 Dec 2026 - STRAIGHT BAR EDGES (user: "make the bars not jagged so they're normal straight edges"; this chart and any similar in the future). REPLACES the "Card.rough option A" waver in the 20 Nov chart style entry.
- Every bar, column and key square on bar/line chart cards has normal STRAIGHT edges (plain rectangles). te_lib Card.rough now draws a plain straight rectangle by default, so existing scripts (make_post_chart.py etc.) follow automatically; never use the hand-printed waver again (env TE_ROUGH=1 restores it only if the user asks).
- Everything else in the 20 Nov chart style stays (axis, dotted gridlines, slim bars, values above bars, static). The paper print texture inside bars is unchanged; only the outline is straight.
- QA: zoom into a bar edge on a 4K frame; the sides must be straight lines, not wavy.

## 1 Dec 2026 - SOLID LOOK IS THE DEFAULT ON EVERY PLATFORM (user, after seeing the solid Facebook version of the CO2 wave card: "this should be the new default for all my scheduled series on both the daily post and the 5pm series"; chose "solid on every platform"). WINS over every older entry about textured paper, paper tooth, printed-ink finish, smoother paper and paper warmth.
- Every card and animated Short in the Daily Post (19:30) and the 5pm Daily Post (still chart series AND animated series: funnel, thennow, h2h, hundred), plus Markets Daily non-stock cards, now renders on a FLAT SOLID cream background #FAF6F0 (RGB 250,246,240) with flat ink: no paper texture, no printed-ink speckle, no sharpening. It is the exact colour of the Facebook solid versions (checked against the 1 Dec China coal Facebook post: decoded pixels 249,244,239 in both). Layout, fonts, colours, animation, sizes (4K daily cards, 1440x2560 existing animated series) and the BT.709 label are unchanged.
- Built in: scripts/anim_shared/ink.py makes SOLID the default (env TE_SOLID=0 restores the textured paper only if the user asks). video_card.py -> video_card_flat.py / flatwide and anim_shared/ink_pipe.py (all animated series) pick it up automatically. The old paper renderers video_flow.py (money-flow), video_card_vflow.py and video_card_wide.py now hand over to the flat renderers (same anim keys) unless TE_SOLID=0. Nothing changes in the task commands.
- Exception still on the old look: video_card_seq.py (station-path cards, rarely used). If a station-path card is chosen, say so in the final message.
- Facebook steps stay exactly as they are (fb_solid.py / the 1080 copy, -fb.jpg pictures for still cards): Facebook keeps its 1080x1920 file, which now looks the same as the other platforms.
- QA: the background must be a plain flat cream with no texture; any visible paper grain is now a defect (it means TE_SOLID=0 was set by mistake). Stock Market Today is unchanged (its own plain white card).

## 1 Dec 2026 (later) - NEW SOLID BACKGROUND COLOUR (user sent a sample swatch, approved the example: "set it as the default background for all my series on both schedules. Only one not to do it for is the stock market today series"). REPLACES the #FAF6F0 colour in the entry above.
- The solid background is now matched to the user's sample #FAF7F0 (250,247,240). scripts/anim_shared/ink.py SOLID_RGB = (251,249,240), chosen by test renders so the ENCODED video decodes to about 250,248,240 (the nearest the video format can land; 247 exactly is not reachable). Applies to every Daily Post (19:30) and 5pm series (still charts and animated), the Facebook copies and the Instagram/Facebook pictures, on every platform.
- NOT Stock Market Today: video_mkts.py does not use ink.py and keeps its own plain white card.
- QA: a frame from the final video should read about 250,248,240 in an empty background corner (old cream read 249,244,239).

## 1 Dec 2026 (night) - FEED PICTURES GET AN EVEN BORDER (user, on the China coal Facebook/Instagram picture: "a more consistent border, shift the title down and source and subheading up ... an easy way so my schedules can re-adjust without remaking the design")
- scripts/feed_image.py no longer centre-crops the 9:16 frame. It finds the card content (title to source line, logo included) on the solid background and fits it into the 1080x1350 picture with the SAME margin on every side (7% of the width, about 76 px), centred, on the exact background colour. The card designs and the videos are unchanged; only the Instagram/Facebook pictures change. Same command as before, nothing to do in the tasks.
- QA for the picture: the gap above the title, below the source line and at the sides must look even (top = bottom; sides at least the same). Env MARGIN=0.06-0.09 adjusts it, FEED_FIT=crop restores the old crop, only if the user asks.

## 1 Dec 2026 (night) - STILL CARD LOGO: CIRCLE + STACKED "True / Economy" BESIDE THE TITLE (user iterated through options, approved: "make that logo positioning the default for the series that use it")
- Applies to every card with the True Economy circle logo (the four 5pm still chart series via scripts/still_chart.py: onevsrest, bycountry, worldshares, longview).
- The circle logo (66 px) moves DOWN so it is vertically centred on the two-line title, and its group ends on the chart's right edge (x 948). Right of it, 7 px gap, a small stacked "True" / "Economy" in the title serif bold (Liberation Serif Bold), lines close together (pitch 0.98 x size), the text block exactly as tall as the white E inside the circle (top of "True" level with the E's top, "Economy" sitting on the E's base line). The title shrinks only as needed to leave room.
- Built in as the default (TE_LOGO_STYLE circle_text, TE_LOGO_FIT e, TE_LOGO_LH 0.98, TE_LOGO_GAP 7). Nothing to set in the task. TE_LOGO_STYLE=circle restores the old top-right circle only if the user asks.
- QA: logo centred on the title lines, text level with the E, nothing touching the title. Reference: the 1 Dec Facebook example (steel card, sample data).

## 1 Dec 2026 (night) - FEED PICTURES: EQUAL BORDER ON ALL FOUR SIDES (user compared it with the thinner uneven border and chose "equal border, all 4 sides"). Refines the even-border entry above.
- scripts/feed_image.py solves for the border that makes top, bottom, left and right exactly the same (for the usual tall cards about 16% of the width, ~173 px on 1080x1350; the card is shown about 16% smaller). Allowed range 5-18% of the width; outside it the minimum-margin fit is used. Built in, nothing to set. FEED_EQUAL=0 restores the thinner uneven border only if the user asks.
- QA: measure or eyeball the picture: the space above the title equals the space at the left of the title and below the source line.

## 1 Dec 2026 (night, later) - FEED PICTURES: TIGHTEN EMPTY GAPS, THEN A THIN EQUAL BORDER (user: the 173 px equal border looked "super zoomed out"). REPLACES the wide equal-border result above.
- scripts/feed_image.py first takes a little height out of the EMPTY horizontal gaps inside the card (subtitle -> chart, axis labels -> footer, footer -> source; each gap keeps at least half its height and 8 px; text and chart are never touched) until the card is 4:5-shaped, then places it with the SAME thin border on all four sides (7% of the width, about 76 px). The card stays as big as before. If a card has too little empty space, the remaining difference goes into an equal border (up to 18%). FEED_TIGHTEN=0 turns the gap tightening off only if the user asks.
- QA: equal space above the title, below the source and at both sides; no text pushed into another line or the chart.

## 2 Dec 2026 - NEW CARD LOOK "news" IS THE DEFAULT (user iterated on the US vs UK tax card, modelled on the 5pm China coal still card, then said "all these changes ... automatically applied to the daily post schedules content series other than the stock market today series. Don't touch the 5pm schedule"). Applies to Daily Post (19:30) cards AND Markets Daily non-stock cards. NOT Stock Market Today (make_mkts.py, untouched) and NOT the 5pm schedule (still_chart.py and the animated series keep their own look; te_lib detects still_chart.py and stays on "textbook" there).
Reference: videos/us_vs_uk-us-vs-uk-tax-final-2026-12-02.mp4 (+ -ig.jpg / -fb.jpg) and the card built by /tmp/make_post_final.py pattern (plain Card API).
- TYPE: every piece of text in the Times-style serif (Liberation Serif = metric twin of Times New Roman): headline, labels, values, footer in Bold; subtitle, small grey lines and source in Italic. Built into te_lib (LOOK "news", default). TE_LOOK=textbook restores the old Lora look only if the user asks. QA: serif Times-style text is CORRECT; Lora is now the old look.
- HEADLINE: a plain two-line STATEMENT of the finding that names who is compared (e.g. "The UK taxes more than the US, / and most of the gap is on spending"), Bold, at most 60 units, flush left, NO black bar (the accent argument is ignored). Never a "Why ..." headline unless the chart itself shows the reason (user 2 Dec: "It says why? But doesn't show who").
- HIGHLIGHT: ONE key word gets a FULL-HEIGHT gold #FACB3A highlight box behind it (top of the tall letters to just below the line, slightly rounded corners). Card.title(l1, l2, mark="word") does this. Pick the single word that carries the story (e.g. "taxes").
- SUBTITLE: grey italic directly under the headline, written like the coal card ("<what is measured>, <unit> · <year>"). Card.subtitle leaves extra room below it (c.top = subtitle + 100) so any key/legend is not crowded; also leave clear space between a key line and the first chart heading (about 70 units).
- NO GRIDLINES / NO VALUE AXIS when every bar carries its value: drop the dotted gridlines and the bottom value-axis tick labels (user 2 Dec). This replaces the axis/gridline bullet of the 20 Nov chart style for such charts. Keep true scale, values outside the bars, straight bar edges.
- LOGO: the black True Economy logo (circle with the E + stacked "True / Economy", same artwork as the 5pm still cards) at the BOTTOM RIGHT, spanning from the top of the footer takeaway line to the source baseline, full black (user tried watermark strengths 40-82% and chose black). Card.save adds it automatically and writes TWO files:
    <slug>.svg       logo pulled in to x 872 so TikTok's right-hand button column (Share etc.) does not cover it -> use for the VIDEO (all platforms' videos/reels)
    <slug>-feed.svg  logo on the card's right edge (x 948) so the right and bottom margins match in the 4:5 picture -> use ONLY for the Instagram/Facebook still pictures
  The footer takeaway is fitted to leave room for the logo (keep it short).
- STILL PICTURES (Instagram/Facebook, when feed_image.py says STILL on the main video): make the pictures from the -feed.svg, not from the main video:
    `cd /tmp && SEED=<SEED> LOOP_LEN=1 AUDIO=/tmp/loop.wav python3 -I video_card.py <slug>-feed.svg /tmp/feed-main.mp4 x && python3 /tmp/tev/scripts/feed_image.py /tmp/feed-main.mp4 <final name>-ig.jpg`
    `cd /tmp && SEED=<SEED> LOOP_LEN=1 AUDIO=/tmp/loop.wav python3 /tmp/tev/scripts/fb_solid.py <slug>-feed.svg /tmp/feed-fb.mp4 && python3 /tmp/tev/scripts/feed_image.py /tmp/feed-fb.mp4 <final name>-fb.jpg`
  Everything else in the 1 Dec picture rule is unchanged (host next to the video, alt text, Instagram type post, Facebook type post).
- QA adds: logo present bottom right, black, not touching the footer text; in the video it sits left of the TikTok button column (card x <= 872); headline is a statement with one full-height gold highlight; no bar beside the headline; no gridlines/value axis on value-labelled bar charts.
- how_company (make_flow.py) has its own title code and is NOT changed by this entry yet; keep it as it is until the user asks.

## 2 Dec 2026 - STILL AREA CHARTS STRETCHED TO THE TITLE AND LOGO MARGINS (user, on the nuclear long-view card: "the chart needs stretching out to match the margin of the title and logo")
- Shares-type cards (worldshares, longview) used a fixed plot width (x 78-832) that left empty space on both sides. still_chart.py now sizes the plot from its labels: left share labels start at x 0 (the title's left edge), the stacked right-hand labels end at x 948 (the logo's right edge). Built in, nothing to set. Rule: stills.md "Card style v2" > STRETCHED.

## 2 Dec 2026 - LONG VIEW GETS A "REST" LABEL ON THE RIGHT (user, on the nuclear card: "it needs something that says Rest so that chart isn't misleading")
- No rest layer is drawn (29 Nov rule stands); still_chart.py now labels the empty space above the layers on the right with the remaining share in grey ("37%" / "Rest"). Automatic for every "partial" chart. Rule: stills.md > REST LABEL.

## 2 Dec 2026 (later) - LONG VIEW: DOTTED 100% LINE + REST ON BOTH SIDES (user: "With a dotted line? And also on the left axis")
- Partial (longview) charts now always run to 100%; a grey dotted line marks the world total and grey "<x>% / Rest" labels sit in the gap under it on the left (first year) and right (last year). Replaces the right-only Rest label above. Rule: stills.md > REST LABELS + DOTTED 100% LINE.

## 2 Dec 2026 (17:00 card) - LONG VIEW: MORE GIANTS, EQUAL-SPACED YEARS, EVENT LABELS HIGHER (user: "Rest should only be for unknown or small contributors"; "the time line labels should go a bit higher"; "the bottom axis could do with some years in an equal spacing")
- Add every big player (max 8 layers) so Rest holds only small producers; name thin layers with an inside note. Year axis = round years at equal steps, centred with ticks (all still charts). Event labels lifted clear of the dotted line on partial charts. Rule: stills.md > LONG VIEW PLAYERS + AXIS + EVENT LABELS.

## 2 Dec 2026 (17:00 card, later) - LONG VIEW RIGHT AXIS LABELS EVERY PLAYER (user: "Make labels smaller if needed and put /Russia underneath USSR and make the chart wider; for Germany do a small line pointing and add it to the right axis, same with Britain")
- Built into still_chart.py for partial charts: every layer labelled on the right in smaller type, thin layers with a leader line, wrapped names, wider plot. Rule: stills.md > RIGHT AXIS.

## 2 Dec 2026 - HIGHER QUALITY: PNG PICTURES, LESS VIDEO COMPRESSION (user: "make the quality better ... would png be better for the images? ... now the videos are flat I think we can increase their quality"). Applies to EVERY task (Daily Post 19:30, 5pm Daily Post, Markets Daily incl. Stock Market Today, Clip Scheduler).
- INSTAGRAM/FACEBOOK PICTURES ARE PNG: name them `<final name>-ig.png` and `<final name>-fb.png` (not .jpg) in every feed_image.py command; feed_image.py writes lossless PNG when the name ends .png (about 300-400 KB). Host, verify and post them exactly as the 1 Dec picture rule says, just with the .png URLs. Log "ig_image"/"fb_image" with the .png names.
- VIDEO QUALITY is built into the renderers: card videos (video_card_flat/flatwide) encode at CRF 10 preset slow, animated Shorts (ink_pipe) at CRF 12, Facebook copies (fb_copy.py/fb_solid.py) at CRF 10. Flat cards stay under 1 MB; a 30 s animated Short is about 35 MB.
- NEVER RE-COMPRESS AT LOWER QUALITY: wherever a task prompt says to re-encode the finished video with `-crf 24` or `-crf 18` (e.g. "<slug>-4k-loop.mp4" or "<slug>-loop.mp4"), use `-c:v libx264 -preset slow -crf 10` instead (keep -pix_fmt yuv420p, the bt709/tv colour options, -c:a copy and -movflags +faststart). Only if a file would exceed 90 MB, raise the CRF step by step (12, 14, 16) until it fits.
- Stock Market Today (video_mkts.py) keeps its own encoder settings, but its final re-encode follows the line above.

## 2 Dec 2026 (evening) - FEED PICTURES: 40 PX BORDER TOP AND BOTTOM (user: "a 40px border top and bottom would look the best")
- scripts/feed_image.py now places every Instagram/Facebook picture (all tasks, all still cards) with exactly 40 px above the title and below the source line (FEED_TB=40, built in). The empty gaps inside the card are tightened first as before, so the card fills the height; the sides get at least 40 px (on the usual tall cards they also come out at about 40 px). REPLACES the 7% equal-border result of the 1 Dec entries. FEED_TB=0 restores the old rule only if the user asks.
- QA: 40 px top and bottom; nothing touching the side edges (logo text included).

## 2 Dec 2026 - NAVY is now #22387F (user: "let's update it to the new one"; was #27457F)
- Changed in scripts/te_lib.py (NAVY), the one place it is set, so the four still chart series and any card that uses navy pick it
  up. Deeper and more purple-blue, so it separates better from the main blue #3670D0. Never write the old hex anywhere.

## 2 Dec 2026 - PALETTE UPDATE, EVERYWHERE (user: "let's update these and remember these colors in the future")
- The True Economy palette is now: medium blue #3670D0, light blue #B3CDEC (was #B3C9ED), red #D94437, green #249972,
  gold #F0C33A (was #FACB3A), navy #22387F (was #27457F). Changed in every renderer and card script (te_lib.py, the card and
  flow renderers, captions, clips, and the four animated series' HTML), so headline highlights, answer colours and charts all
  use the same set. Never write the old hexes in new work. Stock Market Today keeps its own colours where it had them.

## 3 Dec 2026 - FLOW STREAKS STAY INSIDE THEIR RIBBONS (user, on the Buffett vs S&P 500 wave card: "make sure none of the little flow things go outside the charts")
- video_card_flat.py and video_card_flatwide.py now clip every money streak ("flow" and "vflow") to the union of the ribbon shapes, eroded 1 px, so no streak can spill past a ribbon edge (thin ribbons, steep curves, the 8 px stroke, the final soft blur). Built in, nothing to set; fb_solid.py uses the same renderer.
- QA for any card with streaks: take 5-6 frames, mark the pixels that change between them, and check none sit outside the ribbons (thin ribbons and the steep curved edges especially).
- Also 3 Dec (user): for a two-way growth comparison (Berkshire vs S&P 500) the user asked for the wave ribbon style with just two ribbons (reference videos/trend-buffett-berkshire-wave-2026-12-03.mp4, approved "Nice"); a two-bar card with one sliver bar was "a poor visual".

## 3 Dec 2026 - RIBBON / WAVE CARDS: TIKTOK GETS ITS OWN COPY THAT CLEARS THE BUTTON COLUMN (user: "only for TikTok in future")
- Applies to every Daily Post card whose chart or labels run to the right safe-zone edge (wave / ribbon cards, any chart stretched to x 948). TikTok's right-hand button column covers card x > ~890.
- Build the card twice from the same script: the normal full-width version (right edge x 948) for Instagram and Facebook, and a TikTok copy with the chart's right edge and right-hand labels pulled in to card x 872 (the same line the logo uses in the video). Left edge, headline, scale, numbers and animation are identical. Reference: scripts/make_post_wave_duo.py (env RIGHT=872 writes <slug>-tt.svg); render it with video_card.py like the main file, re-encode, colour-tag, host as <name>-tt.mp4, and use that URL ONLY in the TikTok create_post. Log "tt_file".
- Instagram and Facebook are NOT changed (user decision): they keep the full-width file / the -fb copy.
- QA: look at one frame of the -tt file; nothing right of the logo's right edge.
- Also from this card (user, approved "Perfect"): two-ribbon wave for a two-way growth comparison; simple headline "<Name>'s X / vs Y" with the gold highlight over the whole name; chart stretched so the side labels touch the safe-zone edges; a small ribbon's value goes UNDER its ribbon, never on top of the neighbouring ribbon.

## 3 Dec 2026 - MARKETS_MOVE CARDS = "DAY CANDLES" (user iterated on the Bitcoin -10% card; WINS over the Markets Daily prompt's STEP 3 for story type markets_move ONLY: Bitcoin, gold, silver, oil, FX pairs). NOT stock_market (make_mkts.py untouched), NOT central_bank, NOT data_surprise.
The user rejected the hourly line card with falling chevrons ("doesn't look good"). Final approved direction, built with scripts/make_post_daycandles.py (config JSON, see its docstring):
- STATIC: no animation, no chevrons, no pulse. WHITE background (render with env TE_BG_WHITE=1; anim_shared/ink.py then uses pure white instead of the cream #FAF7F0). This white/static look is for markets_move ONLY.
- HEADLINE spans the WHOLE card width: two statement lines of ~27-30 characters each, size fitted automatically, gold #F0C33A full-height highlight on the move number (e.g. "Bitcoin falls 10% in a day," / "its lowest since August 2024"). Number in the headline is computed from the chart's latest price vs the previous close (so it can read 10% when the post caption said 9%: re-check wording at publish time and keep headline, caption and chart consistent).
- CHART = the day's candles: 48 x 30-minute candles of the UTC day (Yahoo 5-minute data aggregated, no invented data), green #249972 up / red #D94437 down, candles fill from the left as the day goes on. NO gridlines, NO axis, NO other text on the chart. Chart is pulled in from the left/right edges (not flush) with a price-tag strip on the right.
- ONLY TWO LABELS, drawn like a trading site (Inter, bold, small caps word + price): an OPEN line = BLACK dotted line across the chart with a GOLD tag (dark text) "OPEN <previous close>", and a CLOSE line = dotted line in red (down day) or teal #249972 (up day) with a matching tag (white text) "CLOSE <latest price>". Open = the previous UTC-day close (verify on a second source), Close = latest price.
- Text on the chart is Inter (trading-site sans); headline and footer keep the Times-style serif; logo bottom right (black circle + stacked True / Economy) flush with the right edge on EVERY platform including the TikTok video.
- TIKTOK COPY (different from the other platforms): set env RIGHT=840 -> writes <slug>-tt.svg where the candles AND the price tags end at card x=840, so there is more white space on the right (TikTok buttons) and the same candles are squeezed into less width, which also makes the chart look steeper. Use the -tt file for the TikTok video ONLY. Instagram and Facebook use the full-width file (<slug>-feed.svg for the picture).
- DELIVERY: the card has no motion, so by the 1 Dec rule Instagram and Facebook get the still PNG (feed_image.py from the -feed.svg video, 1080x1350, names <name>-ig.png / <name>-fb.png), TikTok gets the static video with the music loop (from the -tt.svg), YouTube as before. Hosting, Facebook solid copy (not needed: the card is white and static, post the PNG), colour tag, QA as in the other entries. Log form "day candles".
- PREVIEW RULE: the user approved this look in chat on 3 Dec 2026 after seeing Facebook and TikTok previews; no further preview is needed on normal runs.
- Optional lines the user did NOT choose (do not add): November-low line, 20-day average, tint under the price.
- BUG FIXED 3 Dec: video_card_flat.py / flatwide re-bind the drawing layer so chevrons/pulses render; irrelevant for this static card.

## 3 Dec 2026 - MARKETS DAILY SERIES ORDER (user decision)
Priority: 1) STOCK MARKET TODAY (S&P + six-index grid), 2) Bitcoin or gold mainly, 3) any other commodity ONLY on a shock move or newsworthy story. ALL use the new static white day-candle style (see DAY CANDLES rule above). central_bank / data_surprise stay as secondary triggers.
Stock Market Today new style (preview built, NOT live until approved): make_post_stockday.py - S&P 15-min candles 9:30-16:00 ET, OPEN = previous close (black dotted, gold tag), CLOSE tag teal/red, dollar-gain headline (estimated, labelled), six-market grid (Nasdaq, Dow, FTSE 100, Nikkei 225, Kospi, Hang Seng) with flags. Tags are pushed apart when <58pt. Do not replace make_mkts.py / video_mkts.py until user approves; static, so IG/FB get a PNG, TikTok the video.

## 3 Dec 2026 - STOCK MARKET TODAY DEFAULT = INTRADAY DAY CANDLES (user approved)
New default Stock Market Today card (replaces the old price-line + flashing tiles; make_mkts.py / video_mkts.py are LEGACY, do not use): static, white, full-width serif headline with the estimated-dollar gain highlighted, S&P 500 15-minute candles 9:30-16:00 ET (intraday, NOT daily candles), OPEN (previous close, black dotted, gold tag) and CLOSE (teal up / red down) tags, six-market grid below. Build: `RIGHT=948 TE_BG_WHITE=1 python3 scripts/make_post_stockday.py cfg.json` then `RIGHT=840 ...` for the TikTok copy, then `python3 scripts/render_stock_today.py <slug>` (PNG 1080x1350 for IG/FB, 1080x1920 for TikTok; the logo is shifted 44px further right than the card edge, user request). Data: fetch an hour or more after the close (Yahoo 5m); run stays 18:03 NY. cfg.json keys: line1, line2, mark, footer (takeaway line), source, out. IG/FB get the PNG; TikTok the static video. The scheduled Stock Market Today task prompt must be pointed at these commands.
## 4 Dec 2026 - VIDEOS WITH MOVEMENT GO BACK TO THE PAPER + PRINTED-INK LOOK (user: "for any of the animated flow charts or animated series with movement we should change them back to their old paper and printed look settings ... without changing anything else"). Narrows the 1 Dec "SOLID LOOK IS THE DEFAULT" entry.
- MOVING videos = every animated Short (funnel, thennow, h2h, hundred) and every card whose anim has movement (flow / vflow streaks, pulses, chevrons, sweep): textured paper (assets_public paper, smoothed option B, warm fix) + printed-ink finish, exactly as before 1 Dec. STILL videos (nothing moves: the 5pm still chart series, static Daily Post / Markets Daily cards) stay on the flat solid #FAF7F0 look. Built in, nothing to set: anim_shared/ink.py solid_for(), used by video_card_flat.py, video_card_flatwide.py, anim_shared/ink_pipe.py and yt_build.py (the YouTube copy matches its main video).
- Unchanged: layouts, fonts, colours, the "news" card look, sizes, quality settings, PNG feed pictures (still cards only), Stock Market Today, white-background cards (TE_BG_WHITE=1 stays solid white), and FACEBOOK: Facebook still gets the SOLID version of every video (fb_solid.py and the TE_SOLID=1 animated render set it explicitly).
- QA: on a moving video's main file (TikTok/Instagram/YouTube) the fine paper grain and printed-ink speckle are CORRECT, not a defect; on still videos and on every Facebook -fb file the background must be flat with no grain.
- (3 Dec 2026, user) Stock Market Today candles: the OPEN line/tag is the SESSION OPEN (first candle's open, so the chart starts on it), not the previous close. Headline dollar gain still uses the previous close (market convention), so if the open gaps away from the previous close, check the headline still reads true against the chart.
- (3 Dec 2026, user APPROVED "Nice") Stock Market Today intraday candle card is the saved default look: OPEN = session open; chart label "S&P 500 · 15-minute candles" top-left of the chart; grid label is just "Around the world" (never "S&P 500 · Around the world", it confused); logo 44px further right; takeaway footer line. Headline-vs-open-gap question parked by the user (not decided). The Markets Daily scheduled task prompt WAS switched to these commands on 3 Dec 2026 (user: "Update the schedule").
- (3 Dec 2026, user) REMOVED from Markets Daily: central_bank and data_surprise posts, and the headline-vs-chart check. The task now only does stock_market (first) and markets_move (Bitcoin/gold, other commodities on shocks).

## 4 Dec 2026 - THE LEAGUE REPLACES THE OLD SCHEDULES (user-approved). Markets Daily + Stock Market Today are BINNED.
- Three slots: Premier League 19:30, Championship 17:00, League One 12:30 UK. Every series is in one pool; playbook/league/league.json
  (refreshed daily by scripts/league.py) decides which league/slot a series posts in. Rules: playbook/league/league.md; recipes:
  playbook/league/recipe_card.md and recipe_anim.md. The old rotation, daily_plan.py order, anim_plan.py series limits and the
  weekly ranking.json slots no longer choose what is posted (the weekly Brain still reports; its slot numbers are informational).
- EVERY league post is a Buffer SCHEDULED post (customScheduled at the slot time); nothing goes into the queue any more.
- Wherever older entries say "Daily Post (19:30)" or "5pm Daily Post", read "any league slot": the look, fonts, quality, picture and
  Facebook rules follow the SERIES and its kind (card / still / animated), not the time it posts.

## 4 Dec 2026 - WEALTH AND INEQUALITY: MEN vs WOMEN PAY = PAIRED BARS, MEN BLUE, WOMEN RED, NO GAP DRAWN (user, on the UK gender pay gap card; answered "Yes" to using it for future pay/wealth comparisons in this series)
- For a men vs women comparison in wealth_gap, show the two groups side by side for each period: men in main blue as the £1 (or $1) benchmark, women in red at what they earn per £1 (e.g. 84p / 91p / 93p), values above the bars, "Men" / "Women" under each bar, true scale. Do NOT draw the gap as a separate segment or label (user: "don't show the gap"). Red here is the group colour for women, so no other red "problem" element on the card.
- Headline highlight on the subject words (user chose "gender pay gap" over "halved").
- Reference: videos/wealth_gap-uk-gender-pay-gap-men-women-2026-12-04-ig.png.

## 4 Dec 2026 - TIKTOK COPY FOR EVERY SERIES: THE CHART ENDS AT CARD x 840 (user: "a rule for TikTok only ... a version with more of a right hand margin (just for the chart element only or whatever is the focal point) ... apply it to every series but only for the TikTok version")
- ONE standard for all series: on the TikTok file the focal part (chart, its labels and numbers) ends at card x 840 (frame x 906 of
  1080), the line the user already chose for Stock Market Today, the day-candle cards and the iPhone price card. This REPLACES the
  x 872 in the 3 Dec ribbon-card entry. Headline, logo, footer line and source stay exactly where they are. Left edge unchanged.
- HOW (built in, nothing is redrawn): cards and the four still chart series -> `TT_RIGHT=840` in front of the usual video_card.py
  command (video_card_flat.py scales only the focal groups, anchored on their own left edge and vertical centre; exit 7 = already
  clear, no copy needed; exit 8 = it would collide, use the main video). Animated "Who gets what" (hundred) and "Then vs now"
  (thennow) -> `TT_RIGHT=840` in the render command (anim_shared/ink_pipe.py scales the zone under the title). Funnel and Head to
  head already stop left of the line: no copy. Steps: league/recipe_card.md 7b and league/recipe_anim.md 4b.
- TIKTOK ONLY. Instagram, Facebook (reels, -fb copies and PNG pictures) and the YouTube file are never made from the -tt copy.
- Host as <name>-tt.mp4, use that URL only in the TikTok create_post, log "tt_file", and say in the final message whether TikTok
  got the copy or the main video.

## 4 Dec 2026 - OPTION: ARROW HEADS ON FLOW STREAKS (user, on the League One "Who owns Manchester United?" ribbon card: "arrows works only for specific ones so save it as an option for all flow charts and on the day you can decide what fits best")
- Any card with flow streaks (wave / ribbon cards, money-flow Sankeys, jellyfish and other "flow" / "vflow" ribbons) MAY show a small arrow head on the front of every streak, pointing the way it travels. Switch it on per card with `c.anim["flow_arrows"] = True` before `c.save(...)` (or "flow_arrows": true in the .anim.json). Built into scripts/video_card_flat.py AND video_card_flatwide.py (so it covers video_card.py, video_flow.py, video_card_vflow.py, video_card_wide.py and fb_solid.py); default is OFF, so every existing card is unchanged. For how_company (make_flow.py / make_flow_detail.py write no .anim.json) switch it on with env FLOW_ARROWS=1 on the video command and on the fb_solid.py command. NOT available in the animated Shorts series (funnel, thennow, h2h, hundred: their own HTML renderers) or the station-path cards (video_card_seq.py, dots not streaks).
- It is an OPTION, not a default: decide on the day whether arrows make the direction of the flow clearer for THIS chart (e.g. something moving from one state to another: shares -> votes, then -> now, money in -> money out). Leave them off when the ribbons are thin or crowded, or when direction is already obvious and the arrows would only add clutter. Record "flow arrows on/off" and why in the log "form" field.
- The arrows must never overlap a ribbon edge (user: "make sure they don't overlap the edges"): the renderer keeps each whole arrow head inside its own ribbon and still clips to the ribbon shapes. QA: compare 5-6 frames and check no changed pixel lies outside the ribbons.
- Also from this card (user): the gold headline highlight went on the name ("Glazers"), not on the number ("68%").

## 4 Dec 2026 (evening) - NO GOLD HIGHLIGHT IN ANY TITLE (user: "it can come across as an ad and people may scroll past it rather than focusing on the chart first"; "let's set it as a rule for now, I can always change back")
- Every series, cards and animations: headlines are plain text, no gold block or marker band behind any words. Built in and
  switched off in ONE place per pipeline: te_lib.py `TITLE_MARK` (env TE_TITLE_MARK=1 brings it back; any gold rect drawn inside
  the "title" group is skipped, so hand-written card scripts are covered too), make_flow.py / make_flow_detail.py, and
  `const TITLE_MARK=false` in funnel.html, thennow.html, h2h.html and hundred.html. The `mark` words in data files are still
  accepted and simply not drawn.
- Gold now means one thing: the key number or the answer INSIDE the chart (gold KPI box, gold answer strip, the last share in
  "Who gets what"). Keep those.
- QA: a title WITHOUT a highlight is correct. This replaces every older check that asks for "the gold marker on the right words".
  Write headlines so the surprising words still lead without it.
- Trial: the weekly Brain should compare posts from 5 Dec onwards with the highlighted ones before them.

## 5 Dec 2026 - EACH SERIES GETS ITS OWN TITLE FONT; ASK UNTIL APPROVED (user: "a schedule that doesn't have a definitive font or style should say that to me like a checklist, it asks me every time until I've approved a specific unique font for that series")
- Register: playbook/league/looks.json. Tool: `python3 /tmp/tev/scripts/look_check.py` (run it from the clone, not from /tmp). Fonts: scripts/assets/fonts/.
- BEFORE BUILDING the post: `python3 /tmp/tev/scripts/look_check.py env <series>`. If it prints `TE_TITLE_FONT=<path>`, put that in front of
  EVERY build command of this post (card script / te_lib, still_chart.py, make_flow.py, make_flow_detail.py). Only the title changes face;
  labels, numbers and the logo text keep their fonts. If it prints nothing, build exactly as before (today's font). Look at the render:
  the title must not be clipped or touch the chart; if the font breaks the layout, build without it and say so.
- AFTER SCHEDULING: `python3 /tmp/tev/scripts/look_check.py status <series>`. If it says `font: PENDING`:
  1. `python3 /tmp/tev/scripts/look_check.py fontsheet <series> "<title line 1>" "<title line 2>" /mnt/user-data/outputs/<slug>-fonts.png`
     (today's real title, six options A-F that no other series owns and this series has not been shown), commit + push looks.json.
  2. SendUserFile the sheet (status proactive) and SendUserMessage a short checklist, for example:
     "Style checklist for <series name>:  [ ] Title font: not chosen yet. Reply with a letter (A to F) to set it for this series, or 'more' for six others."
  Do this on EVERY run of that series until a font is approved. Never pick a font for the user.
  Until then the series keeps the font it uses today (user: "it should pick what it currently uses by default but keep showing me that
  until I've approved it"). The sheet shows today's font first, marked NOW; the reply KEEP (`look_check.py approve <series> keep`) makes it
  the series default. Say "KEEP, a letter A to F, or 'more'" in the checklist message.
- WHEN THE USER REPLIES in that chat: a letter -> `look_check.py approve <series> <letter>`, commit + push, confirm in one line
  ("<Series> now uses <font> from the next post"); "more" -> run fontsheet again and send it. Do not re-render the post already
  queued unless the user asks. A font belongs to one series only (the tool refuses a taken font).
- Not wired yet: the animated HTML series (funnel, h2h, thennow, hundred, howbig) still render their own title font. Their runs still ask
  and record the choice; say in the message that it starts once that series is wired.
- Also agreed on 5 Dec, recorded in looks.json "rules", NOT built yet (do not improvise them): main title always above the chart; backgrounds
  never darker than the current cream; animated posts may later be textured or flat; per-post layout options with a no-repeat check.

## 5 Dec 2026 - FACEBOOK PICTURE: RANDOM EQUAL BORDER, 20 TO 100 PX (range widened from 20-60 the same night: "we could even range it from 20px to 100") (user: "for the Facebook one it should vary it each post at random so it can be anywhere from 20-60px border but it should be equal on all 4 sides")
- FACEBOOK pictures only (the <name>-fb.png made from the -fb solid copy): run feed_image.py with `FEED_EQ=20-100` in front, e.g.
  `FEED_EQ=20-100 python3 /tmp/tev/scripts/feed_image.py <name>-fb.mp4 <name>-fb.png`. It draws one border between 20 and 100 px for
  that post (fixed by the file name, so a re-run gives the same picture) and squeezes or opens the card's EMPTY gaps so the same border
  fits on all four sides. Nothing is cropped or stretched; text and chart are untouched.
- It prints `border <n> px equal on all four sides`. If it prints `NOT equal`, still post the picture and say so in the final message.
- INSTAGRAM pictures are unchanged: no FEED_EQ, 40 px top and bottom as set on 2 Dec.
- Log "fb_border": <n> with the post so the weekly Brain can compare border sizes.

## 5 Dec 2026 - PALETTE CHECK: 8 CLEAR COLOURS, THREE STRENGTHS EACH (user approved: "I like those 8", "I like all of that you've shown")
- The clear colours, in every series: blue #3670D0, red #D94437, green #249972, gold #F0C33A, navy #22387F, light blue #B3CDEC,
  MAGENTA PLUM #A8479B (replaces the old plum #84509F everywhere) and orange #E58A2E. Taupe #A3978A stays for "rest / other" only.
- ROSE #D4688F and OLIVE #8A9A46 are retired: never choose them (they are confusable with red, green and orange, worst for colour-blind viewers).
- Orange never sits next to gold. Red and green side by side always carry their labels. Gold and light blue are fills only, never thin lines or small text.
- Every colour has a light and a dark strength (te_lib.FAMILIES: light, main, dark). More than 8 parts in one chart: group the smallest into "Other" (taupe).
- Approved colour SCHEMES for charts whose colours are not fixed by meaning (schemes are NOT built into the templates yet - until they are, keep today's
  assignment): one family dark to light with one accent colour on the leader; different colours leading (not always blue then red); two families.
  Red is never a scheme's main family (it stays for the gap / the problem). Country and thing colours (China red, US blue ...) always win over a scheme.

## 5 Dec 2026 - A NEW LOOK FOR EVERY POST + SIX OTHER OPTIONS (user: "make sure these variations are completely new every time ... based on what the schedule thinks of on the day based on many different options"; "each of the sheets should be finding a potential aesthetic way of presenting the post")
Applies to every CARD and STILL-CHART post (anything built as a card SVG). Not the animated HTML series (funnel, h2h, thennow, hundred, howbig) and not Stock Market Today.
- Tool: `python3 /tmp/tev/scripts/look_options.py` (read its docstring). Log: playbook/league/look_log.jsonl (commit it with the post).
- AFTER the card SVG is built and checked, BEFORE the video: DESIGN SEVEN LOOKS for THIS chart yourself, as an art director would - look at the
  render, see where its empty space is, what the eye should hit first, what would make it feel different from the last posts of this series
  (read the last 10 lines of look_log.jsonl). Write them to /tmp/looks.json: a list of
  {"name": two or three words, "title": "two lines" | "smaller" | "stacked", "title scale": 0.8-1.0, "takeaway": "under chart" | "under title",
   "logo": "bottom right" | "top right" | "bottom left" | "out top left" | "out top centre" | "out bottom centre" | {"frame": [x, y]} (1080x1920 px, above y 300 or below y 1620),
   "chart scale": 0.8-1.0, "align": "left" | "centre" | "right", "vertical": "high" | "balanced" | "low",
   "background": "cream" | "light cream" | "white" | [r, g, b] between the cream (251,249,240) and white, "texture": true/false (moving posts only),
   "colours": "keep" | {"kind": "family", "family": F, "accent": A} | {"kind": "two", "family": F, "accent": A} | {"kind": "lead", "order": [F, F, ...]}}
  with F and A from blue, green, gold, navy, plum, orange. The FIRST look is the one you would post; the other six are the alternatives.
  Every look must be a considered composition (a stacked title only where the chart leaves real room; the logo outside the card only on moving
  posts and prefer above the card - below it the caption covers it). Never random, never the same seven twice.
- Run: `python3 /tmp/tev/scripts/look_options.py make <slug>.svg /mnt/user-data/outputs/<slug> --spec /tmp/looks.json --pick-first --log /tmp/tev/playbook/league/look_log.jsonl --series <series> --seed <YYYYMMDD mod 1000> --title "<title words>" --sub "<subtitle>" [--moving when the card has flow / pulse / other motion] --lock "<hex,hex>" [--free-red]`.
  --lock = every colour that carries MEANING on this card (country and thing colours such as China red or US blue, green for a gain, the focal colour of a
  comparison the caption names). Red stays untouched unless it is only a "focus" colour with no problem meaning (then --free-red). When in doubt, lock.
  The tool rejects looks that overlap, leave the card, go darker than the cream, use a locked or red family, or repeat a look from the last 60 posts,
  prints why, and fills the gaps with its built-in looks.
- POST THE PICK: `python3 /tmp/tev/scripts/look_options.py apply /mnt/user-data/outputs/<slug> P <slug>.svg --log /tmp/tev/playbook/league/look_log.jsonl --series <series>`
  (keep a copy of the original SVG first as <slug>-orig.svg). It prints env such as `TE_BG_RGB=... TE_SOLID=... LOGO_OUT=...`: put that env in front of EVERY
  video command of this post (main video, fb_solid.py, the TikTok copy). Then continue the recipe as normal, QA included. Pictures (feed_image.py) need nothing extra.
- NEVER LET THIS BLOCK A POST: if the tool exits non-zero, prints a note about animation layers it cannot move, or the applied look fails QA
  (anything clipped, overlapping, a label unreadable, a colour that no longer matches its meaning), restore <slug>-orig.svg, build the normal look,
  and say so in the final message.
- TELL THE USER: SendUserFile /mnt/user-data/outputs/<slug>-options.png (status proactive) and SendUserMessage:
  "Posted look: <name>. Six other looks are on the sheet. Reply with a letter (A to F) at least 15 minutes before <slot time> and I will swap it in."
- IF THE USER REPLIES WITH A LETTER in that chat before the slot: copy <slug>-orig.svg back over <slug>.svg, `apply ... <LETTER> <slug>.svg --log ... --series ...`,
  re-render every file with the printed env, QA, host under the same names with -v2, and replace the media in the queued Buffer posts on every platform
  (edit the existing posts; never create duplicates). After the slot has passed: do not change the published post; say the choice is noted for next time.
- Fonts (the series font rule above), the no-highlight title rule, the TikTok copy and the Facebook / Instagram picture rules all still apply on top.

## 5 Dec 2026 (03:00) - FACEBOOK MOTION COPY PER CHART, 10 SECOND MINIMUM, FACEBOOK PICTURE LOGO, REBUILT CHART OPTIONS (user)
1. EVERY CARD VIDEO IS AT LEAST 10 SECONDS, on every platform (user: "yes 10 sec minimum"). The video is as long as its music loop, so: if the indexed
   loop is shorter than 10 s, find a longer one in the same track: `python3 /tmp/loop_music.py /tmp/track.mp3 /tmp/loop.wav /tmp/loop.json --min 10 --max 14`
   (no --at) and use that length as LOOP_LEN. NEVER play a short loop twice to fill the time (a repeated segment is what Meta calls a looping video).
   Silent fallback: LOOP_LEN=10. The animated HTML series keep their own lengths.
2. FACEBOOK COPY OF A FLOW CARD = A CAMERA MOVE CHOSEN FOR THAT CHART (user: "the Facebook animation should be what is most likely to work for that specific
   chart. I liked what we built but can't just do that every time"). For a card with flow / vflow ribbons, make the Facebook reel with
   `<same LOOP_LEN AUDIO SEED and look env> python3 /tmp/tev/scripts/fb_motion.py <slug>.svg <name>-fb.mp4 --move pullback|pan|pushin --focus X,Y [--focus2 X,Y] [--zoom 1.6-2.4]`
   instead of fb_solid.py (read its docstring; X,Y are the card's own units). Decide like an editor, for THIS chart:
   - growth over time, or a flow that starts small and fans out -> pullback from where the story starts;
   - one number or bar is the whole point -> pushin to it;
   - several stages left to right or top to bottom (money flow, many columns) -> pan from the first stage to the last, then out.
   The first close-up must show readable labels, never an empty patch. Do not use the same move as this series' previous Facebook flow post when another
   fits as well; log "fb_move". Look at the frames at 0 s, 1 s and the last second before hosting. Exit 5 or a bad frame -> fb_solid.py as before, and say so.
   TikTok and Instagram keep the normal video. Other moving cards (pulse, arrows only) keep fb_solid.py.
3. FACEBOOK PICTURE (still cards): its logo varies (user: "vary logo position and size on the Facebook post, go with what looks best, it doesn't need to be on
   every post"). Before making the -fb picture: `python3 /tmp/tev/scripts/look_options.py fblogo <slug>.svg <slug>-fbl.svg --seed <YYYYMMDD mod 1000>`, then build
   the Facebook picture from <slug>-fbl.svg (fb_solid.py, then `FEED_EQ=20-100 feed_image.py`). It prints what it did ("top right at 125%", "left out"); log "fb_logo".
   Instagram's picture keeps the card's own logo.
4. BAR WIDTH, AXIS STYLE, ELEMENT ORDER on the options sheet (user: "surely it can just rethink some optimal options on the still sheet"): these live in the
   chart script, so REBUILD the chart for them. When the card has bars or an axis, build one or two more versions of the same chart with a different, equally
   honest presentation (thicker or thinner bars and gaps; gridlines, a baseline only, or direct labels with no axis; largest first or last - a ranking keeps
   its value order; never change a number, a scale or what is compared). Run `look_options.py make` on each build (two or three looks each, own OUTPREFIX),
   then `look_options.py merge /mnt/user-data/outputs/<slug> <pre1>:A,B,C:<note> <pre2>:A,B:<note> ...` so the user gets ONE sheet of six with the note shown
   (e.g. "wide bars, no axis"). `apply` works on the merged prefix. The posted pick (P) still comes from the first `make --pick-first` run.

## 5 Dec 2026 (12:30) - WHAT THE USER ASKED FOR ON THE FIRST LOOK SHEET -> MAKE THESE PART OF EVERY RUN'S VARIATION (user feedback on Italy vs Spain: "make the title smaller", "incorporate Italy and Spain colors", "the chart should go from left to right rather than up to down", "do Italy first", "bring everything in the safe zone so there's a little more of a border", "a shorter title", "stack the key", "add a Y axis")
All three picks on 5 Dec used a full-size two-line title with colours "as now" in the stock position: that is not variation. From now on:
1. TITLE SIZE AND LENGTH. The chart is the hero. Across the seven looks use at least three different title sizes, and the posted pick is NOT always full size.
   Write the title short first: aim for six words or fewer, two short lines. If today's title is longer, one rebuilt option carries a shorter wording of the same claim.
2. COUNTRY AND THING COLOURS ARE THE DEFAULT, not an option. A chart that compares countries uses each country's own colour from the palette
   (Italy green, Spain gold or red, China red, US blue, Germany navy or gold ... still_chart.py MEANING has the list; use the same choices in card scripts),
   then pass those as --lock. A scheme may change only the colours that carry no meaning.
3. INSET = MORE BORDER. A look may set "inset": 0.90-1.0 (look_options.py spec): the whole design sits a little smaller inside the safe zone. Use it on two or
   three of the seven looks, more often on dense cards. The POSTED PICK always stays fully inside the safe zone (no logo outside the card); at most ONE
   of the six alternatives puts the logo outside it.
4. REBUILD OPTIONS (feedback.md rule 4 of the 03:00 entry) now also cover, whenever the chart type allows it and it stays honest:
   - DIRECTION: the same chart running left to right instead of top to bottom (or the reverse) - flows, bars, timelines;
   - WHO COMES FIRST: in a two-sided comparison, the other side first (the title names them in the same order as the chart);
   - KEY: stacked (one item per line) or in one line; or no key with direct labels;
   - Y AXIS: with a labelled axis (a few round ticks) or without, values on the marks;
   plus bar width / gaps and the shorter title. Every sheet of six should include at least TWO options that come from a rebuild, each named for what changed
   (merge note, e.g. "left to right, Italy first", "stacked key, y axis").
5. LEARN FROM THE PICK. When the user chooses or edits a look, write what they asked for in the log line's "name" (as done: "Italy first (user edit of F)") and, on the
   next post of that series, start from that look's direction, key and axis choices instead of the template's - then vary the rest.

## 5 Dec 2026 (12:35) - MINIMAL HEADER OPTION + A CHOSEN LOOK BELONGS TO ITS SERIES (user: "Simplify the title to Italy vs Spain then just have the key underneath and no subheading, let the chart and key do the talking"; "what style F is logged for that series make sure it doesn't show as a choice again for other series")
1. MINIMAL HEADER is a rebuild option on every sheet where the chart can carry it: the title is only the subject in two to four words ("Italy vs Spain",
   "Who pumps the oil"), NO subheading, and the key sits directly under the title. Units and the year move into the axis label, the key or the source line - never
   dropped. The chart and key do the talking. Offer it as one of the rebuilt options; a run may also post it as its pick.
2. SIGNATURE LOOKS. When the user chooses or edits a look for a series, that look belongs to THAT series: record it in playbook/league/looks.json under
   series.<id>.signature_look (layout, description, rule) and log it with "chosen_by": "user". From then on:
   - that series' own posts START from its signature look (direction, key, axis, header style) and vary the rest;
   - NO OTHER SERIES offers it. look_options.py refuses its layout when you pass --series and --log (always pass both); you must also not rebuild another
     series' chart into the same mix (read every signature_look description in looks.json before designing the seven looks).
   Today: country_vs_country owns "minimal title, no subheading, stacked key under the title, left to right, y axis, inset ~92%, near-white".
   The minimal header alone (rule 1) stays available to every series; the full signature mix does not.

## 5 Dec 2026 (12:40) - AXIS CHOICE AND A SECOND-CHOICE CHART TYPE ARE VARIABLES TOO (user: "what about axis choice? Also chart type could be a good variable, like if it works better in a pie chart or something else the scheduler thinks up as another better or close second choice of chart to represent the data")
1. AXIS CHOICE (rebuild options; pick what reads best for THIS chart, and vary it between posts of a series):
   - shown or not: a labelled axis with three to five round ticks / a baseline only / no axis with the value on every mark;
   - gridlines: none, faint horizontal lines, or ticks only;   - side: left or right (right when the latest value is the point);
   - which way round: the measure on the vertical or the horizontal axis (this is the left-to-right / top-to-bottom choice);
   - label: unit in the axis title, on the top tick only ("$40bn"), or in the key.
   HONESTY LIMITS (never varied): bars and areas start at zero; a line chart may start above zero only with the axis shown and labelled; the same scale for
   everything compared; no log scale unless the card says so in words; no second y-axis, ever; ticks are round numbers that include the data's range.
2. SECOND-CHOICE CHART TYPE. Before building, name the best form for the data AND a close second, by the job the data does:
   - parts of one whole (up to 5 parts): stacked 100% bar | donut or pie | grid of 100 dots (the user likes donut and dot-grid charts);
   - parts of a whole (6 or more): bars sorted by size | stacked bar with "Other";
   - ranking: horizontal bars | lollipop / dot plot;      - two points in time: slope chart | paired bars | then-vs-now;
   - change over many years: line | area | small bars;    - A against B on several measures: paired bars | diverging bars | dot pairs;
   - money moving through stages: flow (Sankey) | funnel | numbered sum;      - one number: the number large with a unit grid | one bar against a benchmark.
   Build the second form as ONE of the rebuilt options on the sheet (merge note names it: "as a donut", "as a slope chart"). The posted pick keeps the series'
   own chart type, unless the second form is plainly clearer for this data - then post it and say why in the final message.
   Never: a pie or donut for things that are not shares of one whole, for more than 5 slices, or with slices so close they need the labels to tell apart;
   3-D; a form that hides the number the title is about. The second form passes the same clarity test and QA as any card, uses the same verified numbers,
   and is dropped (not forced) when no honest second form exists. Series whose identity IS the form keep it (the flow / wave charts, the animated HTML series,
   US vs UK central-axis cards, Stock Market Today) - they may still vary axis, direction, key and header.
3. LOG IT: add "chart_type" (and "axis") to the post's log line, and the chosen option's note to look_log, so the weekly Brain can compare forms by views.

## 5 Dec 2026 (League One, Italy vs Spain) - COUNTRY VS COUNTRY: "FLAG BARS" IS A SAVED VARIATION FOR THE SIX-OPTION SHEET (user: "save this flag option as a possible variation for this series 6 still sheet")
- country_vs_country ONLY. When building the options sheet (the rebuilt-chart step), ONE of the six options may be the FLAG BARS build: scripts/make_post_flagbars.py (reference = this card, videos/country_vs_country-italy-vs-spain-2026-12-05-v7.mp4 and -v7-ig.png). It is an option on the sheet, not the default posted look, until the user says otherwise.
- What it is (the user's choices on this card, in order): one-line title "A vs B" in the series font (Bitter), smaller; NO subtitle, NO takeaway line, NO key ("drop the key, there's no need for it": the bars are the flags); bars run LEFT TO RIGHT in two labelled sections ("Size of the economy", "Growth in <year>"), each section on its own scale with tick labels along the bottom and no dotted gridlines; each bar is drawn AS ITS COUNTRY'S FLAG (Italy green / white / red in thirds of the bar length, Spain red / yellow / red bands along the bar) with a thin ink outline; values outside the bar ends in ink; everything inset to 92.5% for a wider border; source line says "each chart has its own scale".
- WHY: plain country colours (Italy green vs Spain red) read as good vs bad (user: "red and green is confusing because it seems like positive and negative"). Never use a plain green bar against a plain red bar for two countries.
- Bar length must still carry the number; add a flagbar() pattern for each new country from its real flag; if a flag cannot be drawn clearly as a bar, leave this option off the sheet.

## 5 Dec 2026 (13:55) - WHICH VIDEO TO SEND THE USER (user: "instead of sending the YouTube video we should send the Facebook or TikTok video: if it's animated the Facebook version, if it's a still the TikTok version")
- This REPLACES the "YouTube for the user" send in every recipe (recipe_card.md step 10, recipe_anim.md step 8) and the "send them the file" note in league.md.
- After scheduling, SendUserFile (status proactive) ONE video, the one that is actually going out:
  - the post MOVES (flow, pulse, arrows, any animated series) -> the FACEBOOK version (<name>-fb.mp4: the fb_motion.py copy for flow cards, the solid copy otherwise);
  - the post is a STILL (feed_image.py said STILL; Facebook and Instagram get pictures) -> the TIKTOK version (the <name>-tt.mp4 copy when one was made, else the main video).
  Send it together with the options sheet and the font sheet when those apply.
- Do NOT send the YouTube file, the YouTube thumbnail, or the YouTube title / description / tags message any more. The user posts only long-form clips on YouTube.
  Do not build a YouTube-only file either (yt_build.py stays unused); files the recipe already hosts for the other platforms are unchanged.
- The final message still says what was posted where and at what time, the look name, and anything that fell back.

## 5 Dec 2026 (14:05) - FACEBOOK FLOW COPY: NO ZOOM, NO CAMERA MOVES (user: "for the animated Facebook ones I'm thinking now I don't want any zoom. Instead sections should be added onto the chart separately or move themselves")
- This OVERRIDES rule 2 of the 03:00 entry: do NOT use fb_motion.py (pullback / pan / pushin) any more. No zoom or camera move on any platform.
- Until the section-by-section version is approved by the user (it is being built and shown to them first), make the Facebook copy of a flow card the
  normal way: fb_solid.py, as before 5 Dec. Do not improvise a build-in of your own.
- Everything else from the 03:00 entry stands: every card video at least 10 seconds from a longer loop (never a loop played twice), the Facebook
  picture logo variation, rebuilt chart options.

## 5 Dec 2026 (15:10, Premier League Ryanair chat) - SECTION BUILD APPROVED FOR FACEBOOK FLOW REELS, VARIED EVERY POST (user, after seeing the Ryanair build-on reel: "Perfect"; for future runs: "Yes but varied each time so a different animation style or pattern but not zoomed in")
- This APPROVES the section-by-section Facebook copy that the 14:05 entry was waiting for. Reference: videos/how_business-ryanair-per-passenger-2026-12-05-fb-v3.mp4 (posted 5 Dec 19:30).
- What the user approved on that reel: NO zoom or camera move; the money coming in (the first stage of ribbons, e.g. the green fares/extras) is on screen from the
  first frame with its streaks running; "straight into the movement" (the user rejected a still-looking opening: the first section is already moving onto the
  chart at frame 0); then each section joins the chart in place with its own label; then the full chart is held with the flow running; one straight music cut.
- VARY IT EVERY POST: a different pattern from the series' previous Facebook flow reel (the order sections arrive - story order, reverse, biggest first - and
  the style of arrival - one by one along each ribbon, one sweep across the whole chart, a fast fan-out all together). Never zoomed. Log "fb_move": "build:<pattern>".
- Build it with scripts/fb_build.py (being built in a parallel chat on 5 Dec: start sections, --order). Where its docstring and this entry differ, this entry
  holds the user's approved look: start straight into the movement with the money-in already showing.

## 5 Dec 2026 (15:20, same Ryanair chat) - COVER FIRST, THEN STRAIGHT INTO THE MOVEMENT (user: "Couldn't show the thumbnail of the chart for a tiny bit before the video?")
- Refines the 15:10 entry: the Facebook flow reel opens on the WHOLE finished chart for about 0.2 s (Facebook uses the first frame as the cover, and Buffer
  cannot set a Facebook cover frame), then cuts to the money-in-only start with the first section ALREADY MOVING (no still pause), then the sections build in.
  This matches fb_build.py's default cover (0.0-0.2 s); never use --no-cover on these reels. Reference: videos/how_business-ryanair-per-passenger-2026-12-05-fb-v4.mp4.

## 5 Dec 2026 (14:55) - FACEBOOK FLOW COPY = SECTIONS BUILD IN, APPROVED (user, after seeing the Berkshire sample: "Looks good")
- This REPLACES the 14:05 holding rule. For every card with flow / vflow ribbons, make the Facebook reel with
  `<same LOOP_LEN AUDIO SEED and look env> python3 /tmp/tev/scripts/fb_build.py <slug>.svg <name>-fb.mp4 [--order i,j,...]` instead of fb_solid.py.
  No zoom, no camera move. What it does: the finished chart for 0.2 s (the thumbnail), then only the START of the chart (start labels, title, takeaway,
  source, logo); each section grows in along its own direction already carrying its streaks, and its end labels, values and node bars arrive WITH it;
  then the whole chart for at least 5 s; it ends once.
- --order: the story order of the sections (indexes into the card's flow list, then vflow). Default = by stage, then top to bottom. Put the smaller /
  baseline section first when the point is how far the other one outgrows it (Berkshire: S&P 500 first, then Berkshire).
- Takes about 4 to 5 minutes. Look at frames at 0.1 s, 0.5 s, mid-build and the last second before hosting: nothing from the end of the chart may show
  early, no start label may be cut. Exit 5 (too short), exit 6 (no flow sections) or a bad frame -> fb_solid.py as before, and say so.
- TikTok and Instagram keep the normal video. Cards with only pulse / arrows keep fb_solid.py. fb_motion.py (camera moves) stays retired.

## 5 Dec 2026 (15:00) - THE FACEBOOK BUILD-IN IS DIFFERENT EVERY POST (user: "Not every run! Each time should be animated slightly differently, just not zoomed in")
- Always call fb_build.py with `--style auto --series <series> --log /tmp/tev/playbook/league/fb_build_log.jsonl` (commit the log with the post).
  auto picks from five styles - sweep (sections grow along their direction one by one), together (all at once, slightly staggered), rise (each rises
  from its lowest edge), widen (each opens out from its centre line), fade (each fades in) - choosing the least used lately for that series and never
  the same as its previous Facebook flow post. Build time and how sharply sections settle also vary a little each post.
- Also vary --order between posts of a series when more than one story order makes sense.
- You may name a style yourself (`--style rise`) when it clearly suits the chart better, as long as it is not the series' previous style.
- Still never zoom, never move the camera. Everything else in the 14:55 entry stands (0.2 s full-chart thumbnail, nothing from the end showing early,
  whole chart at least 5 s, ends once, frame checks, fallback to fb_solid.py).

## 5 Dec 2026 (15:10) - FACEBOOK FLOW POST = SWEEP REEL OR A STILL PICTURE (user: rise / widen / fade / together "don't look good. I think for the flow charts we could also have an option to use just a still post for Facebook")
- REPLACES the 15:00 style list. fb_build.py `--style auto` now picks between only two, at random, never three the same in a row for a series:
  - sweep: the approved reel (sections grow in one by one; build time, settle and --order still vary a little each post);
  - still: a PICTURE of the finished chart (drawn from the card file, no streaks, 4:5 with a random equal border 20 to 100 px). It is written as
    <name>-fb.png and the tool says so: post it to FACEBOOK AS A PICTURE (Buffer image asset with altText, facebook {type "post"}), not a reel.
- together, rise, widen and fade are retired: never use them, even by name.
- Instagram and TikTok are unchanged (the normal moving video). Log "fb_style" with the post.

## 5 Dec 2026 (22:45) - FACEBOOK: PICTURE SIZES VARY, AND SOME REELS SHOW ONLY THE CHART IN THE FEED (user: "different image dimensions for Facebook image posts" and "some animated reels with the headline and source and logo outside the safe zone so in the Facebook feed it will just show the chart until they click on it ... give it different ranges to work with so it's not exactly the same each time")
1. FACEBOOK PICTURES (still cards, and the "still" Facebook flow post): put `FEED_H=1080-1350` in front of feed_image.py together with `FEED_EQ=20-100`
   (fb_build.py --style still already does). Each picture draws a size from square (1080x1080) to 4:5 (1080x1350) - the range Facebook's feed shows
   without cropping - and steps up to the nearest taller size when the card is too tall to keep the border equal. It prints the size used; log "fb_size".
   Instagram pictures stay 1080x1350 with 40 px top and bottom.
2. FACEBOOK REELS (every moving card's Facebook version: the fb_solid.py copy or the fb_build.py sweep reel): after making it, run
   `python3 /tmp/tev/scripts/fb_split.py <name>-fb.mp4 <slug>.svg <name>-fb-split.mp4 --auto --series <series> --log /tmp/tev/playbook/league/fb_split_log.jsonl`
   - exit 0 "ok split ...": post <name>-fb-split.mp4 to Facebook instead. The chart fills the 4:5 feed preview, pushed up close to its top (gap drawn
     6 to 36 px; side margin 18 to 56 px; user 22:51: never cropped square, "pan up closer ... vary how close"); the title sits above the preview (top drawn 60 to 140), the takeaway, source and logo below it
     (logo left, centre or right). Nothing is cropped or stretched.
   - exit 7 "SKIP": this post keeps the normal layout (about half the posts; never three the same in a row for a series). Post <name>-fb.mp4.
   - exit 4: it cannot fit; post <name>-fb.mp4 and say so.
   Look at one frame of the split video before hosting (title fully above, chart whole, source readable). Commit the log. Instagram and TikTok unchanged.
   Note for the caption: on a split post the headline is not visible in the feed preview, so the Facebook post title and first caption line carry it.

## 5 Dec 2026 (23:05) - CHART-ONLY FEED PREVIEW FOR ALL ANIMATED SERIES (user: "save this for all my animated series")
- The 22:45 rule 2 (fb_split.py, about half the posts, never three the same in a row) now covers EVERY animated series' Facebook reel too:
  - still-chart series (One vs the rest, Long view, World shares, By country ...): `fb_split.py <name>-fb.mp4 <slug>.svg <name>-fb-split.mp4 --auto ...` as for cards;
  - the HTML series (Funnel, Head to head, Then vs now, Who gets what, How big): pass `auto` instead of the SVG -
    `python3 /tmp/tev/scripts/fb_split.py <name>-fb.mp4 auto <name>-fb-split.mp4 --auto --series <series> --log /tmp/tev/playbook/league/fb_split_log.jsonl`.
    It finds the header, the chart and the footer from the video itself (cut at the widest empty gaps across every frame, so nothing that moves is cut).
- Exit 4 (no clear header / chart / footer, or a title too tall to sit above the preview) is normal for some layouts: post the normal -fb.mp4 and say so.
  Tested 5 Dec: Head to head, Then vs now and Who gets what split cleanly; a Funnel and a How big (title + logo too tall) fell back.
- Look at a late frame of the split reel before hosting: header whole above the preview, chart whole, footer readable.

## 5 Dec 2026 (23:15) - THREE NO-RULES DRAFTS WITH EVERY STILL POST (user: "when it schedules in the stills it could show three more no-rules posts based on what is currently working ... obviously without copying")
Applies to every run that posts a STILL (still cards, still chart series). Not to moving posts.
1. AFTER the post is scheduled and the options sheet is made, design THREE free drafts of the SAME post: same verified numbers, same claim, same source.
   Each draft is built on ONE finding, and the three use three DIFFERENT findings. Findings come from:
   a) A FRESH WEB SEARCH EVERY RUN (user 23:17: "don't base it off what I sent, it needs to do a fresh search of similar data being represented"):
      3 to 6 WebSearch queries for how this TOPIC is shown (e.g. "Italy vs Spain GDP per capita chart") and how data of the same SHAPE is shown
      (e.g. "two countries compared over time chart", "share of total treemap", "ranking change bump chart"), aimed at data-visual outlets and
      communities (Visual Capitalist, Voronoi, Our World in Data, Statista, Reuters / FT / Economist graphics, r/dataisbeautiful). Use image search too
      when this session has it. Prefer examples with VISIBLE signs of doing well (upvotes, shares, view counts, "most popular" lists) and say which
      had them; when none is visible, say "no engagement data" rather than guessing. WebFetch a page when the snippet is too thin.
      From each useful example take ONE principle in a sentence (e.g. "two countries overlaid at the same scale", "the gap itself drawn as the shape",
      "one huge ratio as the hero") - never its layout, artwork, wording or colours. Append the run's queries, sources and principles to
      playbook/inspiration_log.jsonl.
   b) Our own results in playbook/brain/insights.md (what formats and headlines win on our pages).
   At least two of the three drafts must come from (a). Examples: a topic background colour with a dark surface; a big topic picture sharing the frame
   (halftone cutout style from the long-form videos, drawn or built from shapes - no stock photos of real people, no other brand's artwork); a huge single
   number as the hero; a different chart form (map, treemap / blocks, circles, rank lines); a display headline worked into the picture.
2. NO RULES means: layout, background (dark allowed here), headline type and size, chart form, title length, logo place are all free.
   STILL FIXED, always: the palette colours and their tints (+ black / near-black and white); the True Economy logo somewhere visible; the source line;
   every number exactly as verified; honest scales (bars from zero, one scale, no 3-D, no second axis); readable at phone size; nothing copied.
3. Build each at 1080x1920 (SVG + rsvg-convert or the HTML renderer), look at it, fix anything clipped or unreadable, then:
   `python3 /tmp/tev/scripts/free_sheet.py /mnt/user-data/outputs/<slug>-free.png X.png "<finding it tests>" Y.png "<finding>" Z.png "<finding>"`
   and send it right after the options sheet with one line: "Three no-rules drafts: reply X, Y or Z before <slot> to post one instead." Under each draft the sheet note names the idea and where it came from (the outlet, or "our results").
4. IF THE USER REPLIES X, Y OR Z before the slot: that draft becomes the post - Facebook and Instagram pictures from it (feed_image.py rules), the TikTok
   video as a 10 s still with the same music; same captions; replace the media in the queued Buffer posts (edit, never duplicate). Log it in look_log.jsonl
   with "free": true, "finding": "...", "chosen_by": "user", so the weekly Brain can compare free drafts with template posts.
5. If the user says what they liked about a draft, add it to playbook/inspiration.md (dated) - that is how "what is working" grows.
6. Never let this delay or block the scheduled post: if the drafts fail or time runs short, skip them and say so.

## 5 Dec 2026 (23:30) - THE FRESH SEARCH ALSO SHAPES THE MAIN POST (user: "it's good for ideas without restrictions, also for finding how to best show the specific topic and layout")
- Do the fresh search of how this topic / this shape of data is being shown (23:15 entry, step 1a) EARLY: after the numbers are verified and BEFORE the
  card is built. Do it for every post that has a card or still chart (moving or still), not only stills.
- Use what it finds three ways:
  1. the MAIN POST: choose the chart form and the layout that show THIS topic best (inside the series' rules: a series whose identity is its form
     keeps it, but may still take axis, direction, order, key and header ideas);
  2. the LOOK OPTIONS: at least two of the seven looks take an idea from the search;
  3. the NO-RULES DRAFTS (stills): unrestricted versions, as before.
- Say in the final message, in one line, which idea from the search shaped the main post (or "none fitted"). Log it in inspiration_log.jsonl.

## 6 Dec 2026 (00:05) - THREE LOOK OPTIONS, SIX NO-RULES STYLE EXPERIMENTS, FACEBOOK PICTURE-OR-REEL DICE (user, after the steel example run)
Newest wins: this replaces "six other options" and "three no-rules drafts" in the 5 Dec entries.
1. LOOK OPTIONS: design FOUR looks (P + three). `look_options.py make ... --pick-first` now writes P plus A-C and the sheet shows THREE (A-C).
   At least one of A-C takes an idea from the topic search (5 Dec 23:30). Reply letters are A, B or C.
2. NO-RULES DRAFTS -> SIX STYLE EXPERIMENTS (U, V, W, X, Y, Z), with every post that has a card or chart (still or moving):
   a) Read the series' chart type: looks.json series[<id>].chart_type (e.g. Wave = flow chart / Sankey bump).
   b) Fresh web search for WELL-REGARDED examples of THAT CHART TYPE (not the topic): award winners (Information is Beautiful awards, Kantar),
      top-voted r/dataisbeautiful posts, newsroom graphics desks (FT, Reuters, The Economist, Bloomberg, NYT, Visual Capitalist), classic charts
      (Minard, Sankey), chart galleries (R graph gallery, Datawrapper, Flourish). Say when no engagement sign was visible.
   c) Read the series' recent lines in playbook/league/style_log.jsonl and do NOT reuse an idea from its last 30 runs.
   d) Build SIX completely new styles of the SAME chart with the SAME verified numbers: each a different styling idea (e.g. bubble bump, engraved
      print, neon on dark, hand-drawn, isometric blocks, lines only, a different form of the same chart type). Rules as the 5 Dec no-rules drafts
      (palette and tints + black/white, logo, source line, exact numbers, honest scales, readable on a phone, nothing copied).
   e) `python3 /tmp/tev/scripts/free_sheet.py OUT.png U.png "idea (where from)" ... Z.png "idea" --log /tmp/tev/playbook/league/style_log.jsonl --series <id>`
      and send it after the options sheet: "Six style experiments: reply U-Z before <slot> to post one instead." Commit style_log.jsonl.
   f) The topic search (5 Dec 23:30) still shapes the MAIN post and the looks; it no longer feeds the drafts.
   g) A reply U-Z: as the 5 Dec rule for X/Y/Z (that draft becomes the post; log it in look_log.jsonl with "free": true). If the user likes one,
      offer to add that style to the series' looks.
3. FACEBOOK DICE (animated series): `python3 /tmp/tev/scripts/fb_dice.py roll <series> --log /tmp/tev/playbook/league/fb_dice_log.jsonl`.
   - still_ok false in looks.json (the story needs the motion: h2h rounds, explainers, process paths) -> always REEL.
   - STILL -> Facebook gets a PICTURE post, not a reel. Card series: `fb_build.py CARD.svg OUT --style still`; series rendered from HTML:
     `fb_dice.py still <finished -fb.mp4> OUT.png`. Main picture 1:1 to 4:5, random equal border (unchanged). TikTok, Instagram and YouTube
     keep their videos. If the picture fails (exit 8), post the reel and say so.
   - REEL -> as before (fb_build sweep for flow cards, fb_split about half the time).
   - When the roll is STILL, the six style experiments may use ANY picture shape from landscape 1.91:1 (1080x566) through square to portrait 4:5
     (1080x1350), each chosen to suit the inspiration it is built on; the sheet notes the size. (Reels keep 9:16 drafts.)
   - Say in the final message: "Facebook: picture (dice)" or "Facebook: reel (dice)".

## 6 Dec 2026 (00:11) - FACEBOOK IS PICTURES ONLY (user: "my reels are more risky than the reward, I'm going to just do images now for Facebook")
Newest wins over every older Facebook reel rule (fb_build sweep, fb_split, the dice 50/50, fb_solid / fb_copy reels for Facebook).
- Every series, every run: Facebook gets ONE PICTURE post, never a reel. `fb_dice.py roll` now always prints STILL (looks.json facebook_pictures_only).
- How: card series `fb_build.py CARD.svg OUT --style still`; HTML-rendered series `fb_dice.py still <finished video> OUT.png` (the finished frame);
  still series as before (feed_image.py / fblogo picture). Square to 4:5, random equal 20-100 px border, logo varied (fblogo rules).
- Series that normally need motion (h2h, how_finance, explained): use the finished frame if it shows the whole result; if it does not read on its
  own, skip Facebook for that post and say so (never post a reel instead).
- Do not render Facebook reel versions any more (saves time). The six style experiments may use any shape from 1.91:1 to 4:5 for Facebook.
- Facebook caption rules unchanged (post title, long news-style write-up). TikTok, Instagram and YouTube keep their videos.
- Final message: "Facebook: picture".

## 6 Dec 2026 (00:16) - MAIN FACEBOOK PICTURE: FIXED 4:5 SIZE, RANDOM BORDER ONLY (user: "the border is random but the actual image size should change only in the suggested six style ideas, based on what it thinks could work better based on the research")
- The posted Facebook picture is ALWAYS 1080x1350 (4:5). Do NOT put FEED_H=1080-1350 in front of feed_image.py any more (5 Dec rule retired);
  fb_build.py and fb_dice.py now default to 1350. The equal border stays random, 20-100 px (FEED_EQ=20-100), and the logo varies (fblogo).
- Picture SIZE varies ONLY in the six style experiments (U-Z): each draft's shape (landscape 1.91:1 through square to 4:5, or 9:16) is CHOSEN
  from the research, never at random: use the shape the inspiring examples use or that suits this chart best (wide flows and timelines can go
  landscape, rankings and tall lists portrait). Put the reason in the sheet note, e.g. "landscape: award-winning Sankeys run wide".

## 6 Dec 2026 (00:22) - INSTAGRAM IS PICTURES ONLY, THE SAME PICTURE AS FACEBOOK (user: "Instagram pictures only now ... the same as the Facebook ones, but if it's chosen a different size for Facebook it should be re-adjusted for Instagram's size")
Newest wins over every older Instagram rule (Instagram reels, the Instagram picture "without FEED_EQ").
- Every series, every run: Instagram gets ONE PICTURE post (Buffer image post), never a reel. TikTok and YouTube keep their videos.
- The Instagram picture is the Facebook picture: `python3 /tmp/tev/scripts/ig_fit.py <facebook picture> <instagram picture>`.
  Normal posts: the Facebook picture is 1080x1350, so it is copied unchanged (same border, same logo place).
  When a U-Z style experiment with another shape (landscape, square, 9:16) is posted, Facebook keeps that shape and ig_fit refits the content,
  uncropped, onto 1080x1350 with an equal border. LOOK at the refitted picture before scheduling.
- Instagram captions unchanged (max 5 hashtags). Series that normally need motion follow the Facebook rule (finished frame, or skip and say so).
- Final message: "Instagram: picture".

## 6 Dec 2026 (00:32) - TIKTOK = MOTION ONLY, 6-10 SECONDS; SEND ME ONLY THE TIKTOK VIDEO (user: "the only video you should send me is the TikTok video not YouTube ... 6-10 seconds max (other than the longer animated series) as they are for growth ... if it's a still image series skip TikTok, I want TikTok to be motion only")
Newest wins over the 5 Dec "10 second minimum" and "send the Facebook or TikTok version" rules (Facebook and Instagram are pictures now).
1. TIKTOK ONLY FOR POSTS THAT MOVE. Check the finished main video with `python3 /tmp/tev/scripts/feed_image.py <video> /tmp/x.png`:
   MOTION (exit 2) -> post to TikTok. STILL (exit 0) -> the post is a still: NO TikTok post (Facebook and Instagram pictures only).
   Still series (bycountry, worldshares, longview, onevsrest and every still_chart post) never go to TikTok. Card posts with flow / pulse animation do.
2. TIKTOK LENGTH 6-10 SECONDS for every motion post EXCEPT the long animated series, which keep their own built lengths:
   funnel (about 26-38 s), h2h Head to head (about 34 s), thennow Then vs now (about 28-30 s), howbig How big (about 28 s, paused), hundred Who gets what (about 17 s).
   Card videos: loop_music.py `--min 6 --max 10`; silent fallback LOOP_LEN=8. Never longer than 10 s, never a loop played twice.
3. WHAT TO SEND ME: only the TikTok video (motion posts), plus the Facebook/Instagram picture, the options sheet and the style experiments. Never the
   YouTube version. A still post: send the picture only.
4. Final message: "TikTok: posted (N s)" or "TikTok: skipped (still post)".

## 6 Dec 2026 (02:31) - TIKTOK FLOW VIDEOS PICK ANIMATION + BACKGROUND AT RANDOM; NO A-C SHEET; NINE STYLE EXPERIMENTS (user)
Newest wins over 6 Dec 00:05 (A-C sheet, six experiments).
1. TIKTOK FLOW VIDEOS (any card with flow ribbons, e.g. wave, hundred, how_business, how_company, where_tax_goes, trend flows):
   `AUDIO=/tmp/loop.wav LOOP_LEN=<6-10> python3 /tmp/tev/scripts/tt_flow.py <posted card>.svg <name>-tt.mp4 --series <id> --log /tmp/tev/playbook/league/tt_flow_log.jsonl`
   It picks at random: ANIMATION = "flow" (the plain streak animation, as now) or "build" (0.2 s flash of the finished card for the thumbnail,
   then each section grows in one at a time; always 10.0 s); BACKGROUND = any flat shade between white and cream (a random point, not just the
   ends) or the textured card paper (1 in 3). Never three of the same animation in a row. Chart kept clear of TikTok's buttons. Commit the log.
   Say in the final message: "TikTok: build on #FDFBF6 (10 s)" or similar. Non-flow motion series keep their own renderers.
2. NO LOOK OPTIONS SHEET. `look_options.py make ... --pick-first` now designs only P (the posted look, still a fresh look every post) and makes
   no A-C sheet. Do not send an options sheet or ask for A-C.
3. NINE NO-RULES STYLE EXPERIMENTS, R to Z:
   - U-Z (six): as 6 Dec 00:05 step 2 (fresh search for well-regarded examples of the series' chart type, style_log no repeats).
   - R, S, T (three more): an EXTRA search layer for UNIQUE ways to show THIS chart's data as a STILL PICTURE for Facebook (infographics,
     pictorial / icon charts, maps, proportional shapes, editorial illustration-led charts, annotated single images; award winners, newsroom
     graphics desks, r/dataisbeautiful top posts). Same fixed rules (palette, logo, source, exact numbers, honest scales). Shape chosen from the
     research (1.91:1 to 4:5). Note the idea and source under each.
   - `free_sheet.py OUT.png R.png "idea" S.png "idea" T.png "idea" U.png ... Z.png "idea" --log .../style_log.jsonl --series <id>` (up to 9).
   - Message: "Nine style experiments: reply R-Z before <slot> to post one instead." Replies work as before (Facebook keeps the shape,
     ig_fit.py makes Instagram 4:5; TikTok is not changed by a still draft).

## 6 Dec 2026 (02:48) - LOGO ONLY BOTTOM RIGHT OR TOP RIGHT (user: "the logo can be bottom right or top right")
- Every post, every platform (posted look P, Facebook / Instagram picture via fblogo, TikTok video, style experiments R-Z): the True Economy logo
  sits bottom right or top right only. No bottom left, top left, top centre or outside-the-card spots. look_options.py refuses other spots;
  fblogo picks only those two corners (size 80-150%, or left out about one post in four, as before).

## 6 Dec 2026 (12:25) - STYLE EXPERIMENTS ARE FACEBOOK POSTS, NEVER 9:16 SHORTS (user: "the no rules ones end up rendering like the length of a short, it should be rendering possible Facebook posts not Shorts stills")
- Every no-rules style experiment (R-Z) is drawn as a Facebook picture post: landscape 1.91:1 (1080x566) up to portrait 4:5 (1080x1350),
  shape chosen from the research. NEVER 1080x1920 / 9:16. Lay the design out for that canvas from the start (do not squash a 9:16 layout).
- free_sheet.py refuses (exit 4) anything taller than 4:5 or wider than 1.91:1.

## 6 Dec 2026 (12:30) - FOUR INSTAGRAM-INSPIRED DRAFTS, NO HOUSE RULES, EVERY RUN (user chose option 1: "four drafts built from Instagram-focused articles and roundups (indirect, but automatic)")
With every post that has a card or chart, after the nine style experiments, make FOUR more drafts, letters J, K, L, M:
- Inspiration ONLY from Instagram: a separate fresh search of Instagram-focused sources (roundups of top Instagram data-viz / infographic
  accounts and examples, e.g. DesignRush "Instagram infographic examples", Print "data visualization artists to follow on Instagram",
  Social Media Examiner / Venngage Instagram infographic guides, influencer stats pages showing an account's average likes). Instagram itself
  cannot be opened from the runs; say "Instagram, via roundups" and name the accounts/examples each idea comes from.
- IGNORE the house rules: own colours, own fonts (scripts/assets/fonts has Anton, Caveat, Space Grotesk plus the others), own layout,
  backgrounds, logo treatment. Still fixed: the exact verified numbers, honest scales (areas by sqrt, bars from zero), a source line,
  "TRUE ECONOMY" somewhere, Facebook shape 1.91:1 to 4:5 chosen to suit the idea, nothing copied.
- Four DIFFERENT ideas (e.g. big-number statistic, pictogram, proportional circles, hand-drawn process, carousel-style single slide,
  annotated photo-style card), none from this series' last 30 entries in style_log.jsonl.
- Sheet: `free_sheet.py OUT.png J.png "idea (Instagram source)" ... M.png "idea" --letters JKLM --heading "INSTAGRAM-INSPIRED, NO HOUSE RULES" --log .../style_log.jsonl --series <id>`
  Message: "Four Instagram-inspired drafts: reply J-M before <slot> to post one instead." A reply works like R-Z.

## 6 Dec 2026 (12:37) - INSTAGRAM-INSPIRED DRAFTS J-M: ALWAYS 1080x1350 (user: "Instagram posts are usually a certain dimension so they should all be the same size")
- All four J-M drafts are exactly 1080x1350 (4:5), every time. (Shape still varies only in the R-Z style experiments.)
- User also said the 12:30 test drafts (big number, coins, circles, hand-drawn) did not look good as data visualisation next to the default
  post: a draft must carry at least the information of the default post, not a simplified fact card. Rework of J-M pending the user's answer.

## 6 Dec 2026 (12:40) - J-M ARE REMIXES OF THE DEFAULT POST (user approved: "sounds good, let's give it a try"; tested on Nvidia Q3 FY2027)
Replaces the "four different ideas" part of 12:30. The four J-M drafts:
1. START FROM THE FINISHED DEFAULT POST: same chart job and AT LEAST the same information (every segment, cost, subtotal, cents per $1,
   growth). Never a simplified fact card.
2. SEARCH how the SAME KIND OF DATA is shown elsewhere (e.g. income statements: earnings Sankeys from finance accounts, SankeyMATIC's quarterly
   company diagrams, income-statement waterfalls, stacked-columns-from-zero; for rankings, other ranking charts; and so on), Instagram-focused
   sources first. Name the inspiration under each draft.
3. FOUR REMIXES, each a different visual approach to that information, e.g. dark-mode Sankey with the cost/profit colour code, top-to-bottom flow
   with one bold colour, line-by-line waterfall with subtotals, stacked columns from zero. House colours, fonts and layout NOT required.
4. ALWAYS 1080x1350. Exact numbers, honest scales, source line, TRUE ECONOMY. Check every label for overlaps before sending.
5. Sheet: free_sheet.py ... --letters JKLM --heading "REMIXES OF TODAY'S POST, NO HOUSE RULES".

## 6 Dec 2026 (12:45) - DRAFTS USE THE REAL LOGO (user: "it should always either use my logo with my logo's True Economy text or just the logo without the text")
- Every draft (R-Z style experiments, J-M remixes, any hand-built picture): the True Economy logo itself, never plain "TRUE ECONOMY" lettering.
  Either the circle mark with the stacked "True / Economy" words, or the circle mark alone.
- `from te_logo import logo` (scripts/te_logo.py): logo(right_x, top_y, height, text=True|False, dark=True on dark backgrounds).
  Bottom right or top right only (02:48 rule); never over a label, legend or the source line: render and look.

## 6 Dec 2026 (12:49) - BETTER RESEARCH FOR THE DRAFTS (user chose 1 and 2) + NO ALL-CAPS HEADLINES (user)
1. TRUSTED SOURCES FIRST: for R-Z and J-M, read playbook/league/inspiration_sources.json and search the sources listed under "all" plus the
   series' chart_type (closest key) BEFORE any open search, e.g. "SankeyMATIC Nvidia", "Datawrapper weekly chart ranking", "Visual Capitalist ranked banks".
2. READ THE BEST PAGES IN FULL: WebFetch the 2-3 most relevant results (not just snippets) and note what each does (layout, colour logic, labels,
   annotation, shape) before designing. Name them under each draft.
3. NO ALL-CAPS HEADLINES anywhere (main posts and every draft): headlines and big titles in normal sentence or title case. Small labels and
   short acronyms (US, UK, AI, GDP, R&D) are fine. Before sending, run `python3 /tmp/tev/scripts/caps_check.py <every draft and post>.svg`
   (exit 3 = fix the wording).

## 6 Dec 2026 (13:30) - A SERIES FONT MEANS ALL THE TEXT, NOT JUST THE TITLE (user, on the How (finance) works triple lock card after choosing DM Sans: "Nice in future when I pick a font for a series this is what I mean")
- When the user picks a font for a series, EVERY piece of text on that series' cards is set in that font family: title, subtitle, step labels, values, big numbers, notes, footer takeaway and source. Only the True Economy logo artwork keeps its own lettering.
- Built in: `look_check.py env <series>` now prints TWO lines, `TE_TITLE_FONT=...` and `TE_TEXT_FONT_DIR=...` (Bold / SemiBold / Medium / Italic made by scripts/font_family.py from the Google Fonts family). Put BOTH in front of EVERY build command of the post (card script / te_lib, still_chart.py, make_flow.py, make_flow_detail.py, make_post_flagbars.py). `look_check.py approve` builds the family automatically; if it prints "NO FAMILY" (single-weight display faces) only the title changes, say so.
- Families built today: DM Sans (how_finance), Fraunces (bycountry), Bitter (country_vs_country). Reference: videos/how_finance-triple-lock-april-2027-2026-12-06-v5-fb.png.
- QA: a sans or wider font can run longer than the serif: check every label, big number and the note lines for clipping at the right edge and shrink with fit() when needed (the triple lock card's £250.70 had to be fitted).
- Not wired: the animated HTML series (their fonts live in the HTML templates); record the choice as before.
## 6 Dec 2026 (13:10) - TIKTOK FLOW VIDEOS: COIN FLIP BETWEEN THE SMOOTH BUILD AND THE PLAIN FLOW LOOP (user, after the Nvidia League One card: the old build "was just glitchy and not smooth")
Replaces the "build" half of the 6 Dec 02:31 entry (rule 1). Background choice (white-to-cream or paper) and everything else there stands.
- tt_flow.py still flips a coin per post: ANIMATION = "flow" (the plain streak loop on the whole chart) or "build". It never picks the same one three times in a row for a series.
- "build" is now scripts/tt_build.py (the user's spec): the WHOLE finished chart for 0.2 s (the thumbnail) -> the FIRST column already on screen with its
  streaks moving -> each later stage (the ribbons that start at the same column) grows along its length one stage at a time with a smooth ease
  (about 0.85 s each, 0.95 s apart) -> its node bars and labels fade in WHOLE as it lands (text is never wiped through, nothing from a later stage
  shows early) -> the whole chart holds with the flow running. Cards whose ribbons all start in one column (wave): ribbons grow in one at a time,
  top to bottom. Length = the music loop (6-10 s); it needs about 0.7 s + 0.95 s per stage + 2.5 s.
- Reference: videos/how_company-nvidia-q3-fy27-2026-12-06-tt-v3.mp4 (approved direction). If tt_build.py fails, tt_flow.py falls back to the
  fb_build sweep and says so: mention it in the final message.
- QA for a build video: look at frames at 0.1 s, 0.4 s, mid-build and the last second. Nothing may be half-wiped, no label may appear before its
  section, and the first column must be moving from 0.2 s.

## 6 Dec 2026 (14:41) - LOOK OPTIONS ARE BACK: SIX (A-F), SHOWN AS THE FACEBOOK PICTURE (user: "bring back the adjustment cards ... top 6 variations just for Facebook post")
Replaces 02:31 point 2 ("no look options sheet").
- `look_options.py make ... --pick-first` again designs P + SIX options (TE_LOOK_OPTIONS default 6) and the sheet shows A-F as the
  1080x1350 Facebook picture each look would post (flat background, equal 20-100 px border; TE_LOOK_FB=1 default). Spec SEVEN looks (P + 6).
- They are "top 6 suggested ways of editing the series' current saved style": each changes the variables below, different from each other,
  scored as before (no repeats from look_log, signature looks stay with their series).
- A reply A-F changes ONLY the Facebook (and Instagram, via ig_fit) picture: `look_options.py apply <pre> <letter> post.svg` then rebuild the
  picture. TikTok keeps its video. Log the pick in look_log.jsonl as before.
- Send the sheet with: "Six Facebook looks: reply A-F before <slot> to swap."
- Fixed the colour bug: a colour scheme now moves only real tints of the recolourable colour, so locked highlights (e.g. India's blue
  ribbon) and flag colours never change.
VARIABLES (what the options may change): title size / short title / stacked two-line title / minimal header (never title at the bottom, never
all caps); takeaway under the title or under the chart; colour scheme of the non-locked colours (palette families with light/dark strengths;
country and meaning colours locked; red never a scheme; orange never beside gold); background white to cream (flat on pictures); chart size /
whole-card inset 0.90-1.0, alignment left/centre/right, vertical position; logo bottom right or top right, 80-150%, sometimes none;
chart rebuilds: direction, order, key position/stacking, Y axis on/off, bar width, axis style, second-choice chart type. Fonts are the series'
approved font (the font sheet handles changes).

## 6 Dec 2026 (14:58) - THE SIX FACEBOOK LOOKS MIX FONTS, POST SIZES AND BOLDER COLOUR, EACH A DIFFERENT ANGLE (user: "try different overall fonts, overall post size not just 4:5 and also more experimental on the colour palette. Each should be built to look optimal and take a different angle from the rest by matching certain variations together")
Builds on 14:41. Each of A-F is a coherent DIRECTION (give it a name and an "angle" line), combining choices from every variable group so no
two options feel alike: at least three groups differ between any two options (font, post size, colour scheme, title, takeaway, logo, background,
chart size/place, chart rebuild). Pick each combination because it suits THIS chart, then check it looks finished.
1. FONTS: two options per font, three fonts per sheet: the series' approved font plus two contrasting families from
   scripts/assets/fonts/family (Fraunces = soft editorial serif, DM Sans = clean modern sans, Bitter = sturdy slab; build others with
   font_family.py). Rebuild the card per font: `TE_TEXT_FONT_DIR=<family dir> TE_TITLE_FONT=<family dir>/Bold.ttf python3 <builder> ...`,
   run `look_options.py make <that svg> <pre_font> --spec <spec with "font": "<name>"> --pick-first ...` per font, then
   `look_options.py merge <out> <pre_a>:A,B <pre_b>:P,A <pre_c>:P,A` (merge carries the Facebook tiles). Builders that draw titles with "cb"
   must use "tt" (title) and "tb"/"b" (labels) so the font actually changes.
2. POST SIZE per option: spec "size": "1080x1350" | "1080x1200" | "1080x1080" (landscape "1200x628" only for wide charts). Choose the size
   that suits the chart's shape: tall charts stay 4:5 or 1080x1200; use square only when the chart is wide or the card is REBUILT square
   (a tall card shrunk into a square looks small: do not send that). Instagram still gets 4:5 via ig_fit.py.
3. COLOUR, bolder: new scheme kinds besides "lead"/"family"/"two": "mono" (one family dark to light), "deep" (dark strengths),
   "pair" (two families alternating). Locked meaning colours never change; a family next to a locked colour of the same hue group is
   refused (no navy beside a locked blue). Background rule unchanged (white to cream).
4. Sheet line shows: name · post size, font, colours. A reply A-F posts that option's picture at its own size (Facebook) and 4:5 (Instagram).

## 6 Dec 2026 (15:09) - BORDERS ALWAYS EQUAL ON ALL FOUR SIDES, AT EVERY SIZE (user: "the borders should always be even either side so things will need stretching to fit")
- Every Facebook / Instagram picture, every look option A-F and every refit: the gap from the content to the edge is the SAME on all four
  sides. scripts/equal_border.py does it: it squeezes the empty gaps inside the card when the content is too tall for the size, or opens them
  when it is too wide (text and chart never distorted or cropped). look_options.py tiles and ig_fit.py use it; feed_image.py already does.
- For a size whose shape is far from the card's (square, 1080x1200, landscape), REBUILD the card at that shape first:
  `TE_CARD_H=<948 x (PH - 2B) / (PW - 2B), e.g. 948 for square, about 1066 for 1080x1200> python3 <builder> ...` (te_lib honours TE_CARD_H;
  look_options reads the card's own height). Then make the look from that build. If equal_border still reports "NOT equal", do not send that
  option: rebuild or choose another size. Check small labels stay readable in square builds (crowded rows: choose 4:5 instead).
- Instagram for a non-4:5 option: ig_fit refits with equal borders; if the gaps open up a lot, use the 4:5 build of the same look instead.

## 6 Dec 2026 (17:24) - PAPER BACKGROUND IS AN OPTION FOR FACEBOOK / INSTAGRAM STILLS (user: "add paper background as a background option for Facebook and Instagram stills")
Updates the 1 Dec / 4 Dec "stills stay flat solid" rule: stills MAY now use the textured card paper (printed-ink look), as one background
option among white-to-cream shades. Choose it for some posts, not every post (roughly one in three for the posted look P, and on some A-F options).
- Main picture: `FB_PAPER=1` in front of fb_build.py --style still / fb_dice.py still / feed_image.py prints the finished flat picture onto
  the paper (scripts/paperize.py: background becomes the paper exactly, ink takes its light and shade). Borders and layout unchanged.
- Look options: spec key "paper": true (or "texture": true) makes that option's Facebook tile a paper picture; the sheet line says "paper".
- Instagram: the same picture (copied at 4:5). If an option needs refitting for Instagram, refit the FLAT version with ig_fit.py first, then
  `python3 /tmp/tev/scripts/paperize.py IG_flat.png IG.png`.
- Note it in the final message: "Facebook/Instagram: picture on paper".

## 6 Dec 2026 (20:43) - TIKTOK FLOW VIDEOS: THE PLAIN FLOW LOOP IS THE DEFAULT (user: "let's just keep the flow loop as the default as it's already proven to work")
Replaces the coin flip in 02:31 rule 1 and 13:10. tt_flow.py now always makes ANIMATION = "flow" (the plain streak loop on the whole chart).
The build-in (tt_build.py) is kept but used only when the user asks for it (`--anim build`). The background still varies per post
(any shade from white to cream, or the textured paper about 1 in 3). Length 6-10 s from the music loop.

## 6 Dec 2026 (23:20) - STYLE KITS FOR THE NO-RULES DRAFTS: 20 PROPOSED, NOT LIVE YET (user: drafts "still choosing primarily within a similar colour palette"; wants styles that "actually look good and well put together, not just randomised"; asked for 20 kits researched from successful data visualisation pages)
- playbook/league/kits.json holds 20 complete looks (background, colour roles, font pair, mark style, headline treatment), each built from a researched tradition (FT, Economist, Bloomberg, Chartr, Our World in Data, Guardian, Pudding, Visual Capitalist, Reuters, NYT, Swiss posters, banknotes, 2026 social trends...). Fonts: scripts/assets/fonts/kits (install to ~/.fonts/kits, fc-cache -f). Sample builder: scripts/kit_sample.py.
- STATUS: every kit is "proposed". Scheduled runs change NOTHING until the user approves kits (status "approved") and approves how runs use them. Do not use proposed kits in a run.
- Planned use once approved (told to the user, awaiting the go-ahead): each R-Z / J-M draft picks ONE approved kit that suits the series' chart type ("suits"), layout still comes from the research; build ~14, score, send the best; log the kit per draft; one new kit idea researched per week, added only on approval.

## 6 Dec 2026 (23:25) - STYLE KITS ROUND 1: 7 KEPT, 13 REJECTED, 13 REPLACEMENTS PROPOSED
- User kept kits 1, 2, 6, 7, 11, 14, 18 (status "approved" in kits.json = liked; still NOT wired into runs until the user says to switch kits on). Rejected 3, 4, 5, 8, 9, 10, 12, 13, 15, 16, 17, 19, 20.
- Taste learned (kits.json "taste"): light backgrounds only, classic editorial, plain solid bars, several distinct colours, serif or clean sans headlines. No dark kits, no outlined/glowing/pill/lollipop/hatched marks, no monospace or condensed type, no gradients, no near-mono kits.
- Kits 21-33 are replacements in that direction, status "proposed", awaiting the user's picks.

## 6 Dec 2026 (23:35) - STYLE KITS ARE LIVE FOR THE NO-RULES DRAFTS (R-Z AND J-M) (user: "Okay let's save this"; 20 kits approved: 1, 2, 6, 7, 11, 14, 18 and 21-33)
Replaces the "not live" lines of the 23:20 and 23:25 entries. Applies to EVERY scheduled run that builds R-Z experiments or J-M remixes.
1. Before designing the drafts: mkdir -p ~/.fonts/kits && cp scripts/assets/fonts/kits/*.ttf ~/.fonts/kits/ && fc-cache -f
2. python3 scripts/kit_pick.py <series chart type> 13 --log <series>   -> 13 approved kits, best fit for the chart first, least recently used first. Give the first 9 to R-Z and the next 4 to J-M (one kit per draft, no kit twice in one run).
3. Each draft is built ENTIRELY in its kit: background, text, the story colour (main), second/third/rest, accent, the kit's title and body fonts, header device and headline highlight, bar radius. Never fall back to the house red/blue/navy, never mix two kits, never invent a look outside kits.json. The LAYOUT and chart form still come from the research (trusted sources, 12:49 entry); the kit only decides the look.
4. Still required: Facebook shapes only (R-Z) / 4:5 (J-M), real logo bottom right or top right (te_logo, dark=False - all approved kits are light), no all-caps headlines, every mark labelled directly with its name and value, colour = meaning within a draft.
5. Sheet caption per draft adds the kit name, e.g. "S: unit chart · kit: Mint ledger". Log the kit in style_log (free_sheet --log) too.
6. Look at every draft at full size before the sheet goes out; rebuild any with clashing colours, cramped text or overlaps.
7. NOT affected: the default post, the posted look P and the six A-F Facebook look options (look_options.py: fonts, sizes, title spacing, colour directions). Those keep the house palette and rules exactly as before.
8. New kits: at most one new kit idea a week, shown to the user as a sample (kit_sample.py) and added only on approval. Rejected kits and the "taste" note in kits.json say what to avoid.

## 6 Dec 2026 (23:40) - TEN CHART-FORMAT SERIES ADDED, LEAGUE RESHAPED, FOUR STYLE VARIANTS (user sent 15 reference charts: "add these now and adjust the league table accordingly, also add the ones that would work better as styles ... I can approve the samples as I use them each day")
1. NEW still series (registry.json, rules in playbook/animated/formats.md): halffan, wedges, sizedpie, scorewheel, crossing, donut, figures, bubbles, spread, stackcols. Each is defined by its CHART and a "fits when" rule, not by a topic - any economic/money story whose data fits may run. All Facebook + Instagram pictures only (stills skip TikTok).
2. NO separate sample round: the first scheduled post of each series IS the sample. Build it to formats.md in the house look, send it with the usual A-F options and the R-Z / J-M kit drafts. When the user says which look to save, write it to looks.json series.<id>.main_style and use it from then on. Until then say in the run message "first post of this series - reply with the look to save as its main style".
3. LEAGUE: Championship now has 11 seats and holds the 10 new series plus Country in colour. Its seven established series moved to League One (they keep posting at 12:30 and can win a seat back on merit once new series have 3 posts). Premier League unchanged.
4. RESTED / MERGED (user approved): worldshares and onevsrest merged into longview (one "shares and totals over time" series); thennow, h2h and who_owns rested (the three lowest League One ratings: 0.57, 0.59, 0.72). Ownership splits now run as halffan / sizedpie / donut.
5. STYLE VARIANTS (looks.json style_variants, described at the end of formats.md): dot map for mapfill; highlighted stack and highlighted lines for longview; tinted flow for wave / hundred / how_company / how_business. A variant may appear among the A-F options or drafts; it becomes a main style only when the user saves it.
6. Accuracy for the new shapes is in formats.md and is never relaxed: area carries the value (circle radius and wedge length by square root), shares add to 100, pictogram key printed, real data points only. If the honest picture is dull in that chart, pick another story.

## 6 Dec 2026 (23:45) - COUNTRY VS COUNTRY IS NOW MAP VS MAP (user: "Let's replace it then")
- The series keeps its name, slot (League One), font (Bitter) and two-source rule; its chart changes from grouped bars to two country maps.
- Build: python3 scripts/make_mapvs.py DATA.json OUT [--anim]  (data format in the script header). Mode "fill" (default): one percentage per
  country, each map fills from the bottom to exactly that share of its AREA (area check printed; must match within 1 point). Mode "bands":
  the same 3-5 part breakdown in both maps. Maps are mainland only (overseas parts and specks dropped) and drawn the same size, with
  "Maps drawn the same size, not to scale" on the picture. Long thin countries are refused (exit 5) - choose another pair.
- Big number in each country's colour under its map, country name, one-line verdict, source bottom left, logo bottom right.
- Platforms: Facebook + Instagram picture. TikTok gets the --anim version (8 s, the maps fill up), so this series is NOT skipped on TikTok.
- Topics: anything that is a percentage for both countries from one cross-country source: renewables share, home ownership, tax take,
  workers in unions, adults with degrees, people over 65, savings rate, public spending share, women in work, debt held abroad.
- Dot maps and maps sized to their value are later variants; build them only when the user asks.

## 6 Dec 2026 (23:50) - LEAGUES MIXED: PROVEN AND NEW SERIES IN BOTH (user: "We could mix for now and then once things have more data we can tighten the leagues")
Replaces point 3 of the 23:40 entry.
- Premier League (19:30), 7: unchanged.
- Championship (17:00), 10: Country by country, Where does the tax go, How (finance) works, The long view, Country in colour + Half fan, Donut, Crossing waves, Joined bubbles, Stacked columns.
- League One (12:30), 10: Wealth, How (company) makes money, Price of, £100 then vs now, Country vs country (map vs map) + Layered wedges, Sized pie, Score wheel, Rows of figures, Highlighted spread.
- Promotion/relegation rules unchanged. New series stay protected until 3 posts. No faster first week (not asked for).
- TIGHTEN LATER: when every new series has 3+ rated posts (roughly early-mid January 2027), the weekly Brain report proposes tightened leagues from the data (smaller Championship, weakest series rested) and ASKS the user before changing anything.

## 7 Dec 2026 (00:50) - STILL POSTS GO TO TIKTOK TOO: THE EXACT FACEBOOK PICTURE AS A PHOTO POST (user: "use the exact same post used on Facebook for TikTok still image if it's not got motion")
Replaces the "STILL -> NO TikTok post" part of the 6 Dec 00:32 entry and every "no TikTok" line for still series (stills.md, formats.md, registry).
1. Any post with NO motion (still cards, every still series, chart-format series, and posts whose fb_dice / motion check says STILL): TikTok gets
   the EXACT same picture file as Facebook (the -fb.png, same URL), as a TikTok PHOTO post via create_post on the TikTok channel with an image
   asset, schedulingType "automatic", customScheduled at the same slot time as Facebook. No video is made for it.
2. Caption: metadata.tiktok.title = the headline (max 90 characters); text = 2-4 short lines with the key numbers + "Source: ..." + at most 5 hashtags.
3. Music: Buffer cannot pick TikTok sounds. Tested 7 Dec 2026 (banks picture, post 7716355990345485601): the photo post went out automatically and
   TikTok lets the user choose a sound after it is live. So: no reminder posts. The run's final message lists every TikTok photo post of the run
   with its time and says "add a sound in the TikTok app once it's live".
4. Posts WITH motion are unchanged: TikTok gets the motion video (6-10 s, or the long animated series' own length). Country vs country (map vs map)
   has motion: TikTok gets its fill animation, not the picture.
5. Picture posts count towards Buffer's 10 scheduled-post limit like any other post; schedule them on the day as now.

## 7 Dec 2026 (12:40) - THE R-Z AND J-M DRAFTS ARE REQUIRED EVERY RUN (user: "Why was I only sent 6 Facebook looks, isn't there meant to also be no rules options too?")
On 7 Dec all three slot runs sent only the A-F looks: League One picked its 13 kits (kit_log) but built no R-Z or J-M drafts; no style_log
lines that day. The drafts were only described across several feedback entries. They are now a REQUIRED step in league.md section 2b and
in the final message (section 4). Schedule the post first, then build and send all three sheets. A missing or short sheet must be named in
the final message with the reason.

## 7 Dec 2026 - COUNTRY IN COLOUR MAIN STYLE = MAP + 100% BAR (user iterated on "Who owns the UK's stock market?", Championship 17:00: "Perfect", "Nice all done")
- mapfill posts are built with scripts/make_mapfill_bar.py: banded map + a 100% bar split by the same shares, a dotted arrow from each map band to
  ITS OWN bar section, labels centred beside the bar sections (long names stacked), the map/bar/labels block at 90% and placed on the visual centre
  (centred, then 22 px right and 32 px up). Rules: playbook/animated/stills.md 5a; looks.json series.mapfill.main_style.

## 7 Dec 2026 - LOGO TEXT AS TALL AS THE WHITE E, EVERY SERIES (user: "the true economy text looks big compared to the logo ... add as a rule for all series")
- Wherever the circle logo carries the stacked "True / Economy" words, the text block is exactly as tall as the white E inside the circle: the cap top of
  "True" level with the top of the E, the baseline of "Economy" on the E's base line. The circle size is unchanged; the words get smaller.
- Built in: scripts/te_logo.py logo() (hand-built pictures, chart-format series, map series, drafts R-Z / J-M, kit samples, look options) now sizes the
  text this way; te_lib.Card._logo (every card) and still_chart.py (TE_LOGO_FIT e) already did. Never size the words from the circle (the old 0.40 x
  circle rule is retired). QA: zoom on the logo - text top = E top, text bottom = E bottom.

## 7 Dec 2026 (chat) - "UP-DOWN RUNNING LINE" IS A SHARED STYLE VARIANT, NOT A SERIES DEFAULT (user, on the US jobs November post after many edits; first saved as trend's default, then corrected: "trending now shouldn't have a default ... add it to my schedules knowledge so it can come up on the stills if it's relevant ... as a variant")
- Trending now has NO main style (its form follows the topic). This chart is a SHARED style variant: looks.json shared_style_variants.running_line
  (fits-when rule, series it suits). Any card or still post whose data is a change over time with rises and falls may use it: as the posted
  chart when it is the clearest form, or as one of the A-F options / a rebuilt option. Formats.md "Style variants" lists it too.
- Reference: videos/trend-us-jobs-november-2026-12-07-v12-fb.png; builder scripts/make_post_trend_line.py.
- Line is GREEN where it rises and RED where it falls, one even line weight, small dots in the same colours; faint green fill under rises,
  faint red wedge under a dotted line at the previous peak for falls. No floating labels on the chart and no end-total label.
- Each period's change written IN FULL (+144,000, not 144k) as a SMALL figure in one row under its period name, green up / red down; no
  row label ("Each month" removed). Axis numbers in full in light grey Inter; no "thousands" in the subtitle.
- Chart labels in one sans (Inter), one size per role; headline, subtitle and footer stay in the house serif. Headline = plain statement of
  who did what ("US employers cut 6,000 jobs in November"), not a vague verb ("hiring stalled").
- Things the user rejected on the way: first-reported vs revised figures on the same chart (confusing; mention revisions in the footer instead),
  a shaded band behind the latest period, labels placed inside the green fill, mixed fonts/sizes for labels, a heavier navy line.

## 7 Dec 2026 (20:30) - POST SHAPES: NO VERY WIDE POSTS, MORE SQUARE AND SLIGHTLY LANDSCAPE, MATCHED TO THE CHART (user: "some of the landscape examples are coming way too landscape. There should be more square shaped ones and slightly more landscape than square ... make sure they are allocated to the right variations")
Replaces the "1.91:1 to 4:5" range in the 6 Dec 12:25 entry and every other mention of 1080x566 / 1.91:1.
1. ALLOWED SHAPES (A-F looks and R-Z drafts): 4:5 1080x1350 · 9:10 1080x1200 · square 1080x1080 · 5:4 1080x864 · 4:3 1080x810 (the widest).
   Never 1.91:1 (1080x566), never 9:16. look_options.py and free_sheet.py now refuse anything wider than 4:3. J-M stay 1080x1350 (12:37 rule).
2. MATCH THE SHAPE TO THE CHART (decide from the chart, not at random):
   - tall charts (rankings with 8+ rows, Sankeys/flows with many rows, long stacked lists) -> 4:5 or 9:10.
   - compact charts (pie, donut, half fan, wedges, sized pie, score wheel, bubbles, maps, map vs map, big-number cards) -> square, or 9:10.
   - wide charts (lines over time, columns, stacked columns, crossing waves, spread/histograms, flows with 5 rows or fewer, short bar lists
     of 3-6) -> 5:4, or 4:3 only when the chart has many columns / a long time axis.
   - If the chart cannot keep equal borders and readable labels at that shape (equal_border says NOT equal, or labels touch), rebuild the
     card at the shape (TE_CARD_H) once; if it still fails, use the next TALLER shape. Never squash a tall chart into a landscape post.
3. MIX PER RUN (across the 6 looks + 9 drafts, when the chart allows): about a third square, about a third slightly landscape (5:4 / 4:3),
   the rest portrait. At least 2 square and 2 slightly-landscape pictures in R-Z unless the chart is genuinely tall (then say so).
   Put the post size under every tile (look_options already does; free_sheet captions: add it).

## 7 Dec 2026 (20:30) - NEW LOOK: "CHART FIRST" (user: "headline underneath with subheading and source so all at the bottom, and then make the chart the hero above it")
1. In the A-F looks, AT LEAST ONE look every run is chart first: look spec {"layout": "chart first", "logo": "top right", ...}. look_options.py
   puts the title, the subheading/takeaway and the source together in one block at the bottom and the chart large at the top. Logo top right
   only. Works at any allowed shape (square is especially good). Hand-built series (formats.md) build their chart-first look by hand to the same rule.
2. R-Z and J-M drafts may use it whenever the research or the kit suits it (not forced).
3. This is the ONE exception to "title never at the bottom"; that rule stays for every other look.
4. If the user saves a chart-first look as a series' main style, the TikTok photo copy needs the text block raised clear of TikTok's caption
   area (bottom ~15%): ask before the first such post.

## 7 Dec 2026 (20:45) - NEW LOOK: FULL-WIDTH HEADLINE (user, on the US jobs post: "having title span the whole width like this could be an option and works best for square or landscape but still may work on others ... I actually think this looks a lot better")
1. look_options.py title mode "full width" (needs --title and --sub words): the headline is set on ONE line sized to run the full card
   width (up to 96 px; two full-width lines if it would be under 44 px on one), the subheading on one line under it, logo bottom right.
2. In the A-F looks, include a full-width-headline look in most runs, FIRST CHOICE on square, 5:4 and 4:3 posts; it may also be used at
   9:10 and 4:5. It can be combined with the 20:30 shapes rule (rebuild the card with TE_CARD_H for square / landscape so borders stay equal).
3. Write headlines so they work on one line where possible (about 30 characters or fewer reads best). R-Z / J-M drafts may use it too.

## 7 Dec 2026 (20:55) - CHART FIRST USES THE ONE-LINE HEADLINE (user, on the first chart-first samples: "don't look that good ... could be one line headline and sub title, try that")
- Chart-first looks now use title mode "full width": headline on ONE line across the full width, the subheading on one line under it,
  then the takeaway and the source, all in the bottom block; chart on top; logo top right. Spec: {"layout": "chart first", "title": "full width",
  "logo": "top right", ...} with --title and --sub. The two-line chart-first version from 20:30 is retired.

## 7 Dec 2026 (21:05) - MORE PADDING AROUND THE TEXT + CENTRED-TEXT OPTION (user: "all the examples needed more empty padding for the text; another option could be centring all the text other than the source")
1. More space in the full-width and chart-first looks (built into look_options.py): headline to subheading +10 px, subheading to takeaway
   34 px, text block to source 40 px, and at least 56-70 px of clear space between the chart and the text block. Hand-built looks: same spacing.
2. New look option {"text align": "centre"} (with title "full width"): headline, subheading and takeaway centred on the card; the SOURCE STAYS
   LEFT-ALIGNED. The takeaway goes under the subheading (never centred under the chart, where it would hit the logo). Works with chart first too.
3. Mix them in the A-F looks: chart first (left or centred) at least once a run, full-width headline (left or centred) in most runs.
- (7 Dec 2026, later, user: "update this as a variation. Replace the one we used earlier") The variant is now the SQUARE version: 1080x1080,
  headline on ONE line across the full width in smaller type, a smaller one-line footer (22) and a taller chart so the chart is the main focus.
  Reference videos/running-line-reference-square-2026-12-07.png; builder scripts/make_post_trend_line.py (square build steps in its docstring).
  Instagram gets it refitted to 4:5 (ig_fit.py). The 4:5 two-line version above is retired as the variant.

## 7 Dec 2026 (21:10) - CHART FIRST: ONLY HEADLINE, SUBHEADING AND SOURCE AT THE BOTTOM (user: "too much going on at the bottom, maybe just the question, sub heading and the source, not the other bold sub heading")
- Chart-first looks drop the bold takeaway line entirely (look_options.py does this automatically). Bottom block = one-line headline,
  italic subheading, source. Nothing else. The takeaway can go in the caption instead.

## 7 Dec 2026 (21:20) - CHART FIRST: MORE SPACE BELOW THE TEXT, CHART HIGHER, LOGO IN THE EMPTIEST TOP CORNER (user: "more white space under the subtitle and source and less white space at the top of the chart, and put the logo where there's more white space, which in this case would be top left")
1. Chart-first spacing (look_options.py): subtitle to source about 64 px, source raised 28 px off the bottom, chart pushed up to the top
   (only a small clear zone around the logo, the big text clearance applies to the text block only).
2. Chart-first looks use logo "auto top": look_options tries the logo top left and top right and keeps the corner that lets the chart be
   biggest and highest, i.e. the corner with more white space. TOP LEFT IS NOW ALLOWED for chart-first looks only (exception to the
   6 Dec 02:48 "bottom right or top right only" rule, which stays for every other look). Hand-built chart-first looks: same choice by eye.
3. Spec: {"layout": "chart first", "title": "full width", "logo": "auto top", "vertical": "high", ...} (+ "text align": "centre" for the centred version).

## 7 Dec 2026 (21:30) - MORE WHITE SPACE AROUND THE BORDER FOR CHART-FIRST AND FULL-WIDTH LOOKS (user: "more white space around the border")
- Chart-first and full-width-headline looks get an equal border of 64-100 px (random in that range), never the 20-63 px end of the usual
  20-100 range. look_options.py does this; hand-built versions follow the same range. Other looks keep 20-100.
- (21:40, user: "but not the logo") The wider 64-100 px border applies to the chart and text only. The LOGO stays pinned 40 px from its
  corner of the picture (top left / top right / bottom right), slightly larger (105%). look_options.py pins it automatically when that corner
  is clear; if anything would touch it, the logo stays inside the border as before.

## 7 Dec 2026 (21:50) - THE LONG VIEW IS UPGRADED TO THE LANDSCAPE SHARE-AREA LOOK (user: "Let's do an upgrade to the long view to become more like the example" - Norway's electric car revolution, Jan Rosenow)
1. BUILD: `python3 /tmp/tev/scripts/make_longview_area.py DATA.json OUT` (format in its docstring; sample data playbook/animated/still_data/longview-sample-uk-electricity.json).
   1080x720 (3:2): the ONE exception to the 4:3 widest-shape rule (20:30 entry), for this series only. Facebook and Instagram get it as is
   (Instagram refit to 4:5 with ig_fit.py), TikTok gets the same picture as a photo post.
2. LOOK: 100% stacked area, bottom band first; real points only (yearly, quarterly or monthly), never smoothed; palette colours by meaning
   (fossil dark/orange, low-carbon purple/green/blue, the story band strongest); every band named inside itself or at the right edge;
   one short italic note on the key change; one-line headline + one-line subtitle above; source bottom left; logo top right. Warm grey-cream
   background #EEEAE2. A-F looks may vary title placement (chart first works well) and colours; R-Z / J-M as usual.
3. DATA: the chart needs many numbers, so use DOWNLOADABLE datasets the run can reach from the shell (GitHub only): e.g. Our World in Data
   (github.com/owid/energy-data, co2-data, and other owid repos), Ember / IEA / national statistics only if a CSV is on GitHub. Never type
   hundreds of numbers from a web page by hand.
4. VERIFY (two sources, scaled to big data): check the FIRST point, the LAST point and one MIDDLE point of the story band(s) against a second
   independent source (national statistics, the original publisher); all must agree within 1 percentage point. Shares must add to 100 at every
   point (the builder refuses otherwise). Log the checks.
5. Topics: anything that is shares of one total over 15+ points: electricity mix (any country), energy mix, car sales by fuel, smartphone/
   browser market share, reserve currencies, music revenue by format, tax take by type, jobs by sector, world population or GDP by region.
- (22:05, user: "put the titles on the chart and not at the side even if it's smaller. Also that subheading can be removed in the coal section")
  Every band name goes ON the chart: inside its band, shrinking from 21 px down to 10 px to fit; a band too thin even for that is named
  beside it on the chart with a short leader, in a clear spot touching no other name. Never at the side. NO italic note inside the chart
  by default (the headline and subtitle carry the story).
- (22:10, user: "make my logo smaller and more transparent and nudge the title and subtitle so it starts in line with the vertical line on the left of the chart")
  Long view: logo top right at about 70% of its old size and 75% opacity (user 21:06: "a bit darker, in between"); headline and subtitle start exactly at the chart's left edge (the
  plot's vertical edge), not the page margin. Built into make_longview_area.py.
- (22:20, user: "can we have the data more detailed on this series so it gives that more spiky effect?") Long view: use the MOST DETAILED real data
  available: monthly first, then quarterly, yearly only when nothing finer exists. Monthly sources: Ember monthly electricity data (files.ember-energy.org,
  88 countries, by fuel), Our World in Data grapher CSVs (ourworldindata.org/grapher/<chart>.csv). These sites are NOT reachable from the run's
  shell until the user allows them in the environment's network settings; until then fall back to yearly GitHub data (owid repos) and say so.

## 7 Dec 2026 (night) - RUNNING TOTALS NEED A MEANINGFUL START; MONTHLY RELEASES USE 12 MONTHS OF COLUMNS (user: "I think we could add the rule", after a TikTok comment on the US jobs post: "What a strange graph. Why pick August as the baseline?")
- A running total (the up-down running line variant, or any cumulative chart) may only start at a point that means something: the start of the
  year, a peak or low, a policy change or named event. The subtitle says why it starts there. Never start at an arbitrary recent month just to
  frame the latest few figures: the start point changes the shape, and viewers notice.
- For "what happened this month" releases (jobs reports, monthly CPI, monthly GDP, retail sales and similar) the default chart is columns of each
  period's change over the last 12 periods: the latest period highlighted, negative bars red, a dotted line for the 12-month average, values on the
  key bars. This shows the normal pace, so the latest figure has context. Every month's figure must be verified like any other number.
- Recorded in looks.json shared_style_variants.running_line ("fits_when" and "not_for") and formats.md.

## 7 Dec 2026 (night) - THE BOTTOM LINE MUST HELP READ THE CHART, EVERY SERIES (user, on the US jobs post: the footer "September and October were also revised down by 78,000" "doesn't really clear anything up"; agreed: "Yes")
- The footer / takeaway line under the chart (Card.footer, the bottom line on stills, pictures and drafts) must do ONE of two jobs:
  1. give the context the chart needs to be read (the usual pace, an average, the previous high, what "normal" is), e.g. "The year before, the US
     added about 67,000 jobs a month"; or
  2. state the chart's takeaway in plain words, using only what the chart shows.
- It must NEVER introduce a new fact or idea the chart does not show (e.g. "revisions" on a chart of revised figures with no first estimates).
  Extra facts go in the caption, where there is room to explain them.
- QA question for every post: "Does the bottom line make the chart easier to read, using only what is on the chart?" If not, rewrite it.
- 2026-12-07 22:10 (Long view) MONTHLY DATA NOW AUTOMATIC: a GitHub job (.github/workflows/ember-monthly.yml, every Monday 04:17 UTC) downloads Ember's monthly electricity data and saves data/ember/monthly_generation.csv in this repo (Area, ISO3, Date, Fuel, TWh, Share_pct; ~120 countries, Jan 2015 onwards). Runs read it from the repo after `git pull` (no blocked sites needed). For Long view electricity topics USE THIS MONTHLY FILE (spiky look). Exclude "Net imports"; work shares from TWh so each month totals 100. Still check first/middle/last points against a second source (yearly OWID GitHub data / national statistics, annual average within 1-2 points) before posting. If the file is older than 6 weeks, say so in the final message. Other topics without monthly data: yearly, as before.
- 2026-12-07 22:20 (ALL SERIES, data gathering) GETTING DATA FILES AUTOMATICALLY (wins over "the shell can only reach GitHub"): the shell still cannot download from most sites, but GitHub can. When a post needs a data FILE (CSV/JSON/XLSX: long monthly/quarterly series, full tables) rather than a few figures:
  1. Find the file's direct https URL in the research stage (WebSearch on the official host; e.g. FRED fredgraph.csv?id=SERIES, OWID grapher/<chart>.csv?v=1&csvType=full&useColumnShortNames=true, api.worldbank.org/v2/...format=json, ONS/ECB/Eurostat/BLS CSV links, Ember files).
  2. Write data/requests/<series>-<YYYY-MM-DD>.json = {"why": "...", "urls": ["https://...", ...]}, commit and push (pull --rebase first).
  3. A GitHub job (.github/workflows/fetch-requests.yml) downloads them in about 1 minute into data/fetched/<same name>/ with status.json (ok/error per URL). Do other work meanwhile, then `git pull --rebase --autostash` every 30 s (up to 5 min) until status.json appears.
  4. Use only files whose status says ok. Still verify checkpoints against a second source as always. If a URL fails, try another official URL once, then fall back (yearly/GitHub data or the next series) and say so in the final message.
  Ember monthly electricity is also refreshed weekly at data/ember/monthly_generation.csv (no request needed).
- 2026-12-07 22:20 (Long view) LABELS: names go INSIDE a band only when it can hold a clear big name (18-24 px); every band too thin for that goes in a small one-row key at the bottom right, beside the source (make_longview_area.py default "labels": "mixed"; "key" = everything in the key). No small leader labels.
- 2026-12-07 22:25 (Long view) SAVED as the series default (user: "let's save that and save this series"): monthly data + big labels where they fit + small key bottom right for thin bands; sample = still_data/longview-sample-uk-electricity-monthly.json. Thin neutral "Other"/"Oil and other" bands: use clear mid grey #A3A3A3 (#8C8478 looked brown/orange on the chart next to gas). Check that every key colour looks the same on the chart.
- 2026-12-07 22:33 (Long view, and any energy chart) SOURCE COLOURS - two approved sets (user liked A and C, rejected B mint/olive). Old blue #3670D0 wind read as water.
  A "sky wind, deep-water hydro": Wind #9CCBEA, Hydro #22387F, Solar #F0C33A, Bioenergy #249972, Nuclear #A8479B, Gas #E58A2E, Oil and other #A3A3A3, Coal #2E2E2E.
  C "pale air wind": Wind #DCE6EE, Hydro #3670D0, rest as A.
  Pick per post whichever makes most sense and looks best for THAT chart: C when wind is a big band (keeps the other sources standing out and the chart light), A when wind is smaller or hydro matters (water reads as deep blue). Always render and look before choosing; same source = same colour across one post. Never use one blue for both wind and hydro. Other topics: give each band a colour that matches what it is (water blue, sun gold, coal near-black, money green...), check at a glance nothing reads as something else.
- 2026-12-07 22:33 (Long view) Band names are black on every band; white only on very dark bands like coal (make_longview_area.py picks this automatically by brightness).
- 2026-12-08 09:45 (ALL STILL POSTS) PICTURE QUALITY (user: "up the quality for all my still posts"):
  FACEBOOK picture = 2048 px on the long side (4:5 -> 1638x2048, square -> 2048x2048, 1080x1200 shapes scale the same): add FEED_LONG=2048 in front of the
  Facebook feed_image.py command (same FEED_EQ etc.; the layout and border are worked out exactly as before, only drawn bigger from the full 2160-wide frame).
  A Facebook still made straight from an SVG (make_*.py stills, Long view, map vs map...): rasterise with rsvg-convert so the LONG side is 2048
  (e.g. 1080x720 landscape -> `rsvg-convert -w 2048 X.svg -o X-fb.png`). Never enlarge a finished 1080 PNG - always draw from the frame/SVG.
  INSTAGRAM picture stays 1080 wide (Instagram shrinks anything wider). TIKTOK photo posts get the INSTAGRAM file (same picture, 1080 wide - TikTok's maximum is
  1080x1920; the 2048 file would be rejected or squashed). This replaces "TikTok gets the exact Facebook file": same picture, right size per platform.
  QA: check the -fb.png is 2048 on its long side and the -ig.png 1080 wide before hosting.
- 2026-12-08 10:15 NEW SERIES "mirror" (Mirror totals) added at the user's request (from a reference chart they sent): rules formats.md section 11, script make_mirror_totals.py, starts in the Championship like every new series; first post = the user's sample, they save the main style on the day.

## 8 Dec 2026 - SIZED PIE MAIN STYLE = PIE + RANKED LIST, SIGN IN EACH SEGMENT, SOFT PAPER (user, League One reserve currencies post: "I quite like E but could we add the currency sign in each segment"; sign font "2 looks good"; "like a softer version of the card and printed ink"; strength "B looks good" = option 2)
- sizedpie ONLY. Saved in looks.json series.sizedpie.main_style; reference videos/sizedpie-main-style-reference-2026-12-08.png. Every sizedpie post starts from it.
- Layout: 1080x864, one-line full-width headline + italic subheading; the sized pie on the left with no labels on the wedges, a currency sign (or the thing's own short symbol) inside each segment in Inter Bold, nothing on "All others"; ranked list on the right (colour square, name, value); takeaway line, source, logo bottom right; all other text in Fraunces.
- Finish: SOFT card paper + printed ink = `python3 /tmp/tev/scripts/soft_paper.py FLAT.png OUT.png --strength 0.6` on the finished flat picture (the full paperize look was too strong; 35% was too faint). The user rejected nothing else: an "aged textbook page" sample (darker, speckled) was shown and not chosen.
- Not decided by the user: whether the soft paper is on every sizedpie post or only some. Use it on every post until they say.
- Read short replies in context: "finer" / "For" in this chat meant an EFFECT on the background and elements, not a font. When a one-word reply could mean two things, build the likeliest and say which reading was taken.

## 8 Dec 2026 (13:00) - FINISH DICE: HALF THE STILL POSTS GET THE CARD TEXTURE + PRINTED INK, SOFTNESS VARIED (user: "add this printed ink and card texture style to like 50% of future posts ... it can apply to already different coloured backgrounds and cards ... vary the softness of the texture of the card and the ink"; ranges: "the paper effect was as pronounced as I'd like it on the one we did so it can go softer than that but only a little more textured. The ink could go more pronounced"; Sized pie "should also join the 50% dice roll")
Applies to EVERY series' STILL picture (the Facebook / Instagram picture and the TikTok photo post), every league slot. Replaces the "paper roughly one in three" choice of the 6 Dec 17:24 entry and the "soft paper on every post" line of the Sized pie main style. Moving videos are not changed (they keep their own paper look).
1. AFTER the flat picture is finished and checked (look, background shade, borders, logo: all as now), roll:
   `python3 /tmp/tev/scripts/finish_pick.py <series> --log /tmp/tev/playbook/league/finish_log.jsonl`
   - {"finish": "flat"}: post the flat picture as it is.
   - {"finish": "paper", "paper": P, "ink": I, "cmd": ...}: run the printed command on the flat picture
     (`soft_paper.py FLAT.png OUT.png --paper P --ink I --seed N`) and post OUT.png. Never pick the values by hand.
2. What it does: the picture keeps its OWN background colour (white, light cream, cream, any tinted card): only the card's tooth is laid
   over it. Paper softness 0.30-0.70 (0.60 = the approved reserve-currencies post; mostly at or below it, only a little above). Ink
   softness 0.45-1.20, never below the paper value (the ink may be clearly more printed than the paper). About half the posts are
   flat; a series never gets the same result three times in a row.
3. Instagram: refit the FLAT picture first when the shape is not 4:5 (ig_fit.py), then run the same soft_paper command on it. TikTok photo = the Facebook picture.
4. Do NOT use FB_PAPER=1 / paperize.py for posted pictures any more (it replaces the background colour and is the full-strength look the user found too strong). A-F look options may still show a "paper" tile: build it with soft_paper.py at values inside the ranges.
5. LOOK at the finished picture at full size: small text must stay crisp and readable; if it does not, lower --ink once (not below the paper value) and say so.
6. Log "finish" ("flat" or "paper P / ink I") in the post's log line and say it in the final message ("Finish: flat (dice)" or "Finish: card texture 0.52, ink 0.80 (dice)"). Commit finish_log.jsonl.

## 8 Dec 2026 (13:30) - LOGO VARIANTS: WORDS ONLY, OR NO LOGO, IN THE LOOK OPTIONS AND THE NO-RULES DRAFTS (user: "a logo variant of either not having the logo or just having the text could also be added to all schedules variants and no rules stills")
Adds to the 6 Dec 02:48 / 12:45 logo rules (which stay for position: bottom right or top right; top left only on chart-first looks).
1. Three logo styles now exist: FULL (circle + stacked "True / Economy", the default), WORDS ONLY (the stacked words alone, in the logo's own lettering, a little larger), NO LOGO.
2. A-F look options, every run, every series: at least ONE option uses words only and at least ONE uses no logo; the rest keep the full logo. Card series: look spec key
   `"logo style": "text"` or `"none"` (look_options.py; the sheet line says "(words only)" / "(no logo)"). Hand-built series (formats.md, maps): `logo(..., mark=False)` from te_logo.py for words only, or leave it out.
3. R-Z style experiments and J-M remixes: across the 13 drafts use all three styles - roughly a third full logo, a third words only (`logo(right_x, top_y, height, mark=False)`), a third none. Never plain "TRUE ECONOMY" capitals typed by hand: the words-only style is the logo's own stacked lettering.
4. The POSTED picture is not changed by this entry: it keeps the full logo (and the existing fblogo variation on the Facebook picture) unless the user picks an option or saves a style that says otherwise.
5. A picture with no logo still carries the source line; never remove both.
- 2026-12-08 13:35 (Facebook pictures) TOP/BOTTOM BORDER VARIES: user felt the top and bottom margin looked a bit much on some posts. The side border stays random 20-100 px (FEED_EQ); the top/bottom border is now a random 50%-100% of the side border per post (feed_image.py, FEED_TBR default 0.5-1, never under 16 px; card gaps are reshaped as before). Nothing to add to the command. Log the "border sides X, top/bottom Y" line.

## 8 Dec 2026 (13:45) - THE US DOLLAR IS GREEN (user, on the reserve currencies post where the dollar was drawn blue: "usd should have been coloured as green, it makes the most sense")
- Every series, hand-built pictures included: when a part is a CURRENCY or money itself, colour it by the thing, not by the country: US dollar = green #249972 (dollar bills), not US blue. Euro gold, yen plum, pound navy, renminbi red (China), "all others" taupe. US blue stays for the United States as a country or economy.
- still_chart.py MEANING already maps "dollar" to green; hand-built builders (formats.md series, maps, card scripts) must make the same choice. Check before rendering: "is this part a country, or a thing with its own colour?" (the 1 Dec CLOSEST COLOUR rule).
- Reference: videos/sizedpie-main-style-reference-2026-12-08-usd-green.png. The 8 Dec post itself had already been published with the dollar in blue.

## 8 Dec 2026 (14:30) - NEW DEFAULT LOGO FOR EVERY SERIES: THE "TE LOCKUP" (user, after iterating on the Championship half fan post: "Nice save my new logo as the default for all series")
- The logo is now the black TE lettering from the user's own logo (cut from the white-on-black TE artwork the user sent; saved as
  scripts/assets/te_mark_black.png) beside the words "True" / "Economy" stacked and LEFT-ALIGNED (Lora Bold; user: "it should line up at the left").
- Proportions (user-approved, option 1 of two): the TE is exactly as tall as the word block, from the cap top of "True" to the tail of
  the "y" in "Economy"; the words are sized so that block fits (a little smaller than the old circle text); the TE then sits 6.75% of its
  height HIGHER so it is centred on the gap between the two words. Gap TE -> words 0.22 x the height. Black on light, white on dark.
- Built in, nothing to set: scripts/te_logo.py lockup() / logo() (hand-built pictures, chart-format series, map series, drafts R-Z / J-M,
  kit samples), scripts/te_lib.py Card._logo (every card), scripts/still_chart.py (still series). The old circle logo is retired;
  env TE_LOGO_LOCKUP=0 brings it back only if the user asks. logo(..., text=False) (mark only) is unchanged for now.
- Reference: videos/anim_halffan_housing-england-tenure-2026-12-08-v17-fb.png; standalone lockup scripts/formats/halffan_2026-12-08/te-logo-lockup.svg.
- QA: TE and words present, words left-aligned on one edge, TE centred on the gap between "True" and "Economy", nothing touching the logo.

## 8 Dec 2026 (14:30) - FOOTER VARIATION 1 SAVED: "SOURCE ON THE LINE" (user: "I'm going to give you some footer variations to save, you can save this first one")
- Bottom of the picture: ONE short line of source text on the left (e.g. "Source: MHCLG English Housing Survey 2025-26 · percentages
  rounded", about 15 px, warm grey, no italic needed) and the TE lockup on the right, both sitting just above ONE thin ink line
  (about 2.4 px) that runs the full content width, from the left border to the logo's right edge. The source baseline sits a few px
  above the line (about 15 px of clear space at 1080 wide), level with the bottom of the logo's words; no takeaway line in this footer.
- Keep the source short enough for one line (full source in the caption). Never let the line cross text.
- It is a saved VARIATION (looks.json footer_variants.source_on_line), not yet the default: use it on posts where it suits, and
  among the A-F looks; more footer variations will follow from the user. Builder reference: scripts/formats/halffan_tenure_2026-12-08.py
  with spec scripts/formats/halffan_2026-12-08/U-v17.json (logo_rule_full, src_size 15, src_y).

## 8 Dec 2026 (14:40) - DEFAULT HEADLINE FONT = THE TIMES-STYLE SERIF, LIBERATION SERIF BOLD (user: "let's make the title font we used for this the new True Economy default but only for the headline; the other fonts will be chosen the same way they are now")
- Every series' HEADLINE (main title) is set in Liberation Serif Bold (the free twin of Times New Roman Bold; scripts/assets/LiberationSerif-Bold.ttf)
  unless the user has approved a series font for that series (looks.json series.<id>.font: today Fraunces for bycountry, DM Sans for how_finance,
  Bitter for country_vs_country - those stay). Labels, numbers, subtitles, sources and the logo words keep the fonts chosen exactly as now.
- Built in: `look_check.py env <series>` now prints TE_TITLE_FONT=<assets/LiberationSerif-Bold.ttf> for any series without an approved font
  (so te_lib cards, still_chart.py, make_flow.py / make_flow_detail.py pick it up when the env is put in front of the build, as the recipes say);
  the five animated HTML templates (funnel, hundred, h2h, thennow, howbig) draw their two title lines in it ('TE Headline' @font-face);
  hand-built chart-format pictures (formats.md house look) use it for the headline.
- The series font sheet still runs for series without an approved font (it now shows this font as the NOW / KEEP option).
- Reference: videos/anim_halffan_housing-england-tenure-2026-12-08-v17-fb.png ("Who owns England's homes", one line, full width).
- Also 8 Dec: that post's look (donut, kit Slab and cream colours) is NOT Half fan's main style (user: "it's not a half fan"); halffan main_style stays unset.

## 8 Dec 2026 (15:00) - THE FOUR FIXED FOOTERS, ON EVERY POST AND EVERY NO-RULES DRAFT (user, after footer rounds 1-2: "these are the 4 variations that should be fixed from now on to all posts and even no rules generations")
Every picture/card/still/draft ends with ONE short source line (one line; full source in the caption) + the TE lockup logo, laid out as
ONE of these four (reference builds scripts/formats/halffan_2026-12-08/F2b.json, F6b.json, F8.json, F9.json):
  rule_above            thin ink line across the full content width just above the row (about 10 px above the logo), source left, logo right
  divider               source LEFT; logo right with a thin upright divider just left of it
  logo_underline        source left; a line under the logo only (left of the TE to the end of "Economy")
  logo_underline_bleed  as logo_underline, but the line carries on past the right border and off the edge of the picture
- Code: scripts/te_footer.py footer(variant, left, right, bottom, source, ...) and pick(series) (rotates day by day per series, so all files
  of one post share it). `look_check.py env <series>` now also prints TE_FOOTER=<pick>; with that env in front of the build (the recipes
  already put look_check's env in front of every build) te_lib cards (takeaway moves up, chart bottom H-128), still_chart.py (no title logo),
  make_mapfill.py, make_mapfill_bar.py, make_mapvs.py and make_mirror_totals.py draw the fixed footer. Hand-built pictures, chart-format
  series and EVERY R-Z / J-M draft must draw it with te_footer.footer() (any of the four; a draft may pick by its kit's look, still one of
  the four, logo dark=True on a dark kit). On te_lib cards the "bleed" line stops at the card's right edge (the picture fit adds the border).
- NOT wired yet (keep their approved layouts until the user says): make_longview_area.py (long view: user's top-right logo + bottom-right key,
  7 Dec), the animated HTML series (funnel, hundred, h2h, thennow, howbig) and make_flow.py / make_flow_detail.py (how_company money flows).
- The earlier "source on the line" footer (variation 1, saved 14:30) is not one of the four fixed footers.
- QA: one of the four is present, the source is one line and left-aligned, nothing touches the logo or the line, the line never crosses text.

## 8 Dec 2026 (15:10) - HEADLINE FONT VARIATIONS: THE TIMES-STYLE DEFAULT + THREE IN THE SAME VIBE, PICKED AT RANDOM (user: "pick 3 more that are in that vibe")
- Headline (main title) font for every series WITHOUT its own approved series font is one of four, rotating per series per day:
  Liberation Serif Bold (the Times-style default), STIX Two Text Bold, Newsreader Bold, Libre Caslon Text Bold. Other text unchanged.
- Code: scripts/te_headline.py pick(series); files in scripts/assets/fonts/headline/. `look_check.py env <series>` prints
  TE_TITLE_FONT=<file> and TE_TITLE_FAMILY=<family name> (te_lib cards, still_chart, make_flow use the file; hand-built SVG builders put the
  family name in the headline). Install the files first: mkdir -p ~/.fonts/headline && cp /tmp/tev/scripts/assets/fonts/headline/*.ttf ~/.fonts/headline/ && fc-cache -f
- The animated HTML series keep the default (Liberation Serif Bold) for now. Comparison sheet: the four on "Who owns England's homes".
- (15:15, user: "2 4 and 7 look good as variants") The three headline variations are STIX Two Text Bold, Libre Caslon Text Bold and PT Serif Bold
  (PT Serif replaces Newsreader). te_headline.py and looks.json updated.
- 2026-12-08 18:45 (ALL POSTS) CAPTIONS UPGRADE (user approved; newest wins over older caption rules where they clash). Keep: number-led hook, source line, hashtag limits, alt text on every picture, Facebook news-style write-up.
  HANDLE: the Instagram handle is now @truconomy (Buffer may still show the old channel name "trueecon" - never use that). Never write @trueecon.
  SEARCH WORDS (all platforms): before writing, pick the 2-4 phrases a person would actually type to find this topic (e.g. "world wealth inequality", "UK home ownership", "reserve currency", "US China trade"). Put the main one naturally in the FIRST sentence (keep the number-led hook: "2% of the world's wealth..." -> "World wealth inequality: the poorest half of adults own just 2%..."), the others naturally further down. No keyword lists, no stuffing; hashtags match the words used.
  TIKTOK (photo posts and videos): title (max 90 chars) = the hook. Description 500-900 characters: line 1 hook with the search phrase (first ~80 characters must work alone); then 2-4 short plain sentences explaining the chart with the key numbers; one line of context (why it matters / what changed); a question people can answer in the comments; "Source: ..."; 3-5 hashtags. Short paragraphs, no wall of text.
  INSTAGRAM: first sentence = search phrase + the number. Body as now (short lines, key figures, one context line). CALL TO ACTION aims at SENDS and SAVES (Instagram's strongest signals): rotate, never the same two posts running, e.g. "Send this to someone who still thinks X", "Save this for the next time someone says Y", "Tag the friend who needs to see this"; "Follow @truconomy for one clear chart a day" at most one post in three. Then source, then max 5 hashtags.
  FACEBOOK: unchanged (title + 900-1,300 character news-style write-up, max 2 hashtags), but the opening line carries the search phrase, and about one post in three ends with a share prompt ("Share this with someone who...") instead of the question.
  Log the search phrases and the CTA used in the post log ("kw", "cta") so the weekly Brain can compare them.
- 2026-12-08 19:05 (Instagram refit of non-4:5 pictures, ig_fit.py / equal_border.py) user: "it should keep the subheading with the heading and the under caption with the source; the chart and key seem shifted to the right rather than centre". Now: the extra height goes only into the gaps directly above and below the chart (split evenly), so title+subheading stay together and takeaway+source stay together; the chart block (chart + key) is centred left-to-right. Always refit the FLAT picture, then run the soft_paper finish on the result (ig_fit warns if it is handed a textured one).
- 2026-12-08 21:15 (Stacked columns) MAIN STYLE SAVED from a reference the user sent (Steve Rattner, "AI hardware is now more than half of the trade deficit"): user likes "this layout with the key like this and lots of bars" and says these do well at this size. Default = scripts/make_stackcols.py (see registry render line): 3:2 landscape exception (like the Long view), 24-40 thin columns, one story layer at the bottom in a meaning colour + grey for everything else, key top left inside the chart, labels at the right end, total on top, short note for spikes. Pick topics where one part's growing (or shrinking) share of a total is the story, e.g. AI hardware in the US trade deficit, gas in UK electricity, interest in UK government spending, China in US imports.
- 2026-12-08 21:10 (Stacked columns) LOGO: small TE lettering ONLY (no circle, no "True Economy" words), about 24 px tall at 1080 wide, BOTTOM RIGHT tucked into the corner (16 px in, safe zones ignored for the logo - user 21:13), coloured #89847C (between the bar grey and dark grey, user 21:11). Built into make_stackcols.py (default logo_pos "footer").
- 2026-12-08 22:30 (ALL STILL POSTS) NO MORE PAPER BACKGROUND (user: "I mentioned a paper background earlier today let's drop that I don't want any more"). Cancels the 8 Dec 13:00 finish dice and the softer paper on Sized pie: every still picture (Facebook, Instagram, TikTok, A-F looks, drafts) is posted FLAT on its own solid background. Never run soft_paper.py, paperize.py or FB_PAPER=1 on a posted picture. finish_pick.py always prints "flat"; still log "finish": "flat".
- 2026-12-09 00:10 (ALL SERIES, looks) NEW LAYOUT VARIATION "HEADLINE BAND" (user idea, approved after samples): headline + subheading + logo in their own band at the TOP or BOTTOM, band colour taken FROM THE CHART for cohesion (header_band.py --bg auto picks the chart's main strong colour; white or ink text by brightness), each section sized to its content with an even border (56 px at 1080 wide) so the card's dimensions follow the title and chart (taller charts -> taller card, capped at 4:5). Joins the layout rotation with chart first and full-width headline in the A-F looks; allowed in R-Z / J-M drafts only when it works. Render the chart without its headline/subheading first, then run header_band.py.
- 2026-12-09 00:10 (Headline band) COLOUR UPDATE (user: "grey might have worked better, a bit less spammy"): the band uses the chart's own quiet grey (header_band.py --bg auto now picks the chart grey), not the loud story colour. Only when a chart has no grey does it use a soft light tint of the chart's main colour. Ink text on light bands, white on dark.
- 2026-12-09 00:12 (Headline band) FINAL LOOK (user, after grey and black samples): the band is BLACK (#1A1A1A) with a WHITE headline ONLY; the subheading and the logo go back on the chart section (render the chart with its subheading and its normal logo, headline left empty, then `header_band.py CHART.png OUT.png --title "..."` - defaults are now black band, white text, no sub, no logo in the band). Header or footer, even borders, size follows content, never past 4:5.
- 2026-12-09 00:15 (Headline band) the headline in the black band is CENTRED (header_band.py default --align centre).
- 2026-12-09 00:20 (Headline band) the headline is SIZED TO FILL the band: widest line = band width minus the side margin on each side, and the gap above (to the capitals) and below (to the last baseline) equals the side margin (56 px at 1080) - equal margins all round. Fewest lines (1-3, balanced) that give a 58-100 px headline. Built into header_band.py.
- 2026-12-09 00:25 (Headline band) FINAL (user approved step by step): headline in LIBRE FRANKLIN Bold, white, centred, sized to fill the black band with equal margins; the black continues all round the picture as a frame, and the chart sits in a cream panel with rounded corners inside it (header_band.py defaults: --font "Libre Franklin", --frame 1). Subheading + grey TE logo stay inside the chart panel. Header or footer. Joins the A-F layout rotation; R-Z / J-M drafts only when it works.
- 2026-12-09 00:26 (Headline band) the black space above the headline (header) / below it (footer) and at its sides now equals the gap between the headline and the chart panel - no extra black at the outer edge.
- 2026-12-09 00:27 (Headline band) panel corners VARY: rounded or square, about half each (header_band.py --corners auto, fixed per post by file name; --corners round / square to force).
- 2026-12-09 00:35 (ALL SERIES, looks) NEW LAYOUT VARIATION "ARTICLE CARD" (user, from an Economist post; approved): for charts that NEED MORE EXPLAINING. Chart on top in a cream panel (rounded or square corners, varied) on black; below it an article-style section: short red kicker (Libre Franklin), elegant serif headline, a 1-2 line italic standfirst that explains what the chart shows, white TE logo on the right with clear breathing room. Fonts rotate between three sets the user liked: A Newsreader, B Instrument Serif, C Playfair Display (`scripts/article_card.py CHART.png OUT.png --kicker ... --title ... --stand ...`, --fontset auto). Render the chart with its subheading/source but no headline first. Kicker = 2-4 words naming the topic; standfirst = plain-words explanation, every fact in it verified like the rest of the post. Joins the A-F layout rotation (chart first, full-width headline, headline band, article card); R-Z / J-M drafts only when it works. Never taller than 4:5 (shorten the standfirst).
- 2026-12-09 00:36 (ALL RUNS) Send the user BOTH the scheduled Facebook picture and the scheduled Instagram picture (Instagram file = TikTok photo) with SendUserFile before the final message, every run (league.md section 4).
- 2026-12-09 02:05 (ALL SERIES, looks) NEW LAYOUT VARIATION "LIGHT ARTICLE CARD" (user, from an Economist post): same as the article card but light - the text section is the OTHER light colour from the chart (chart on cream -> WHITE section; chart on white -> CREAM section #F6F2EA), red kicker, black serif headline, optional dark-grey italic standfirst, black TE logo beside it; the section sits at the TOP or the BOTTOM of the chart, no frame (`article_card.py CHART.png OUT.png --theme light --pos top|bottom ...`). Same three font sets. Logo once only: when the standfirst + big logo are used, render the chart WITHOUT its own small logo; with no standfirst the chart keeps its small logo. Added to the layout rotation as its own top and bottom variations (user: "if we're running out of variation slots just add it as another top and bottom").
- 2026-12-09 02:10 (ALL extended header/footer looks: headline band, article card, light article card, and any other added header or footer) LOGO LIVES IN THE HEADER/FOOTER, NEVER ALSO ON THE CHART: render the chart with no logo (make_stackcols logo_pos "none"; other renderers: leave the logo out), then the section script places it - article cards: right margin, centred on the whole text block, clear gap from the text (78 px at 1080); headline band: white TE at the right, centred top-to-bottom, with the same space kept on the left so the centred headline stays centred. Light article card uses Newsreader or Playfair only (user: Instrument Serif looked weird there).
- 2026-12-09 02:12 (extended header/footer looks) LOGO POSITION (user correction): in line with the MAIN HEADING - TE the same height as the heading capitals, sitting on the first heading line, right edge exactly on the right margin (article cards, light article cards and the headline band). Replaces "centred on the text block".
- 2026-12-09 02:10 HEADLINE BAND (user correction + new variant): NO logo in the headline band - the logo stays on the chart as before (render the chart with its normal logo, header_band.py --logo none is now the default). The "logo only in the header/footer" rule applies to the ARTICLE CARDS only. New variant: white band + black headline (--theme light), rotating with the black band (--theme dark).
- 2026-12-09 02:13 ARTICLE CARDS LOGO (user, replaces 02:12 "in line with heading"): logo goes in the text section CORNER - header (text on top): top-right corner; footer (text at the bottom, incl. the dark card): bottom-right corner; 40 px in from both edges, size about 1.1x the headline size (made bigger 02:12, middle option). The standfirst keeps clear of a footer logo.
- 2026-12-09 02:15 ARTICLE CARDS LOGO (user, refines 02:13): the corner logo sits on the SAME margins as the text in that section - right edge on the text margin, header: top level with the top of the text, footer: bottom level with the last text line. Not a separate smaller inset.
- 2026-12-09 02:17 ARTICLE CARDS LOGO (user): in a HEADER the logo top lines up with the top of the MAIN headline (its capitals), not the red kicker. Footer unchanged (bottom on the last text line); right edge on the text margin.
- 2026-12-09 02:18 ARTICLE CARDS LOGO (user): header-on-headline approved ("Yes"); on the DARK card the logo is smaller (about 0.85x the headline size vs 1.1x on the light cards).
- 2026-12-09 02:19 (headline band + article cards) CHART SHAPE (user): never force the chart area square - render the chart at the size its series is designed for (e.g. stacked columns 3:2, 1080x720; never pass a square "size" just for these looks). The card height simply follows the chart + text section; only if the whole card would pass 4:5 is the chart scaled down (keeping its shape).
- 2026-12-09 02:36 ARTICLE CARDS LOGO (user picked, replaces the plain corner logo): TE in the section corner (header: top right, level with the main headline capitals; footer: bottom right, level with the last text line; right edge on the text margin) with a 5 px SEPARATOR LINE just left of it, same height as the logo. Logo about 0.9x the headline size on light cards (smaller on the dark card). Line: light grey #CFC9BF on light cards, #6A655E on the dark card. article_card.py --logo-style sep_v is the default.
- 2026-12-09 12:37 (user) MORE VARIATIONS + APPROVED HEADLINE FONTS: A-F must show MORE of the built layout variations (chart first, full-width headline, headline band dark/light, article card dark, light article card) - at least three of the six, rotated run to run. Every headline uses an approved font only: series font if approved, else Times-style / STIX Two Text / PT Serif / Libre Caslon Text; band = Libre Franklin; article cards = Newsreader / Instrument Serif / Playfair (light: Newsreader or Playfair). The font sheet (look_check.py fontsheet) is cut down to the approved headline fonts only, as a reference card. See league.md section 2b LAYOUT VARIATIONS.
- 2026-12-09 12:56 (user) APPROVED HEADLINE FONTS are now FIVE, picked at random for the headline of every look/variation: Times-style (Liberation Serif), DM Serif Display, Gloock, Frank Ruhl Libre, Libre Caslon Text. STIX Two Text and PT Serif dropped. The headline band keeps Libre Franklin (clear writing); article cards keep their own sets. Files in scripts/assets/fonts/headline/ (install them with the FONTS SETUP line).
- 2026-12-09 12:59 (user) ARTICLE CARDS (dark and light) now pick the HEADLINE font at random from the five approved headline fonts too (shown and approved). The italic standfirst keeps its font set (Newsreader / Instrument Serif / Playfair). Only the headline band keeps Libre Franklin.
- 2026-12-09 18:30 (FUNNEL series) FACEBOOK + INSTAGRAM PICTURE = THE "WIDE FUNNEL" (user, on the Premier Dollar General Q3 2026 post, after "stretch this one out for the Facebook version", "do the kept bit to match the other labels but the gold colour", picking H from the saved-layout sheet and "extend the chart downwards to fill the space": "Nice can we remember this way of showing it for Facebook and insta"). Replaces `fb_dice.py still` (finished video frame) for the funnel's Facebook and Instagram pictures:
  `python3 /tmp/tev/scripts/funnel_picture.py <the same data.json as the video> /mnt/user-data/outputs/<final name>` -> `<final name>-fb.png` (1638x2048, Facebook) and `<final name>-ig.png` (1080x1350, Instagram). It redraws the funnel as a vector picture from the video's own data: two-line QUESTION headline (PT Serif Bold, left; company default "How much of every $1 did <Company> keep?"), italic subheading, the funnel spanning the full width and running down to the footer, every stage labelled left of the column like the video, the FINAL amount labelled the same way in gold (#E0A800, "Profit kept" + "3c per $1") - NO gold box on the picture - and one of the four fixed footers. TikTok keeps the animated video (its gold box stays). LOOK at it before hosting (labels clear, nothing clipped). Reference: videos/anim_funnel_earnings-dollar-general-q3-2026-2026-12-09-v4-fb.png; looks.json series.funnel.main_style.
- 2026-12-09 18:40 (FUNNEL pictures) NO FLOW DASHES on the wide-funnel Facebook/Instagram picture (user, after seeing the test without them: "That looks good save that"). funnel_picture.py now draws clean ribbons by default; --dashes only if the user asks.
- 2026-12-10 20:25 (ALL SERIES) INSTAGRAM GETS REELS AGAIN FOR MOVING POSTS (user: "start posting the animated ones on Instagram again as well as TikTok, only when it is one with movement ... good for reach, and Instagram does not need to follow the monetisation policy as it is not monetised"). Replaces the 6 Dec 00:22 "Instagram pictures only" for MOTION posts: when the motion check says MOTION (exit 2), Instagram gets the SAME video as TikTok as a reel (Buffer metadata.instagram {"type":"reel","shouldShareToFeed":true}), same dueAt as the other channels, Instagram caption rules (search phrase first sentence, send/save CTA rotation, at most 5 hashtags, no firstComment). STILL posts: Instagram keeps the 4:5 picture as now. Facebook unchanged: pictures only (the Facebook picture of the moving post, as now). Instagram is not monetised, so the Facebook monetisation checks do not limit its content.
- 2026-12-10 20:38 (FUNNEL series) VIDEO = FLOW LOOP OF THE STILL (user: "save this for that animated series"; prefers the still to the count-down). scripts/funnel_video.py data.json OUTDIR SLUG -> SLUG-auto.mp4: wide-funnel still, money flowing top to bottom along every ribbon (density 2.6), 6 s seamless loop, paper or flat by coin flip, title centred with the uploaded company logo centred above it, subtitle UNDER the chart above a small source line + small TE (no footer lockup), chart stretched to fill. The user asked to REMEMBER: when they upload a logo it must stay inside the Instagram safe zone - everything incl. the logo sits inside the 4:5 centre crop (y 285-1635 of 1080x1920) that Instagram feed/Explore shows. Posts to TikTok + Instagram reel; Facebook keeps the funnel_picture.py still (normal footer). registry.json render switched; funnel_short.py count-down retired.
- 2026-12-10 22:08 NEW SERIES "Ranked map" (rankmap): user wants the Visual Capitalist ranked-bars + heat-map look as a series ("looks good as a heat map with numbers"). Starts in the Championship, approve the look on its first post. formats.md section 12; scripts/make_rankmap.py; sample still_data/rankmap-sample-europe-debt.json (SAMPLE figures - every real post needs the usual two sources).
- 2026-12-11 01:50 RANKED MAP main style (user picked option 6 and refined it): pale TRACK bars with square-ish ends and a plain grey rank number, RAISED map (soft shadow, white borders) with rank circles, colour BANDS not a gradient. Band set follows the data ("tone" in data.json): "bad" (default; higher is worse, e.g. debt) = mostly bad colours - deep red, red, red-orange, orange, gold, pale yellow, and green ONLY for the very lowest (bottom 5% of the range); "mixed" = green, light green, gold, orange, red; "neutral" = blues; "reverse": true when lower is worse. Small band key bottom right. Not the round bars/orange gradient of the Visual Capitalist reference (user: the first sample was too close a copy).
- 2026-12-11 01:53 RANKED MAP colours (user): the "bad" band set steps dark green -> light green -> pale yellow -> gold -> orange -> red-orange -> red -> deep red (no jump from dark green straight to pale yellow); greens only for the lowest few.
- 2026-12-11 01:54 RANKED MAP (user): no grey tracks behind the bars (bars "plain" is the default) and no stray grey land poking into the bar area (unranked Iceland-type bits are skipped).
- 2026-12-11 01:55 RANKED MAP spacing (user: bottom felt crammed vs the top): bars stop ~58 px above the footer, map ends above the key, key sits clear of the footer; the space above the bars tightened a little.
- 2026-12-11 01:56 RANKED MAP: user approved this card as the series DEFAULT ("save this as the default for this series") - videos/rankmap-sample-2026-12-10.png is the reference; make_rankmap.py defaults = plain bars, raised map, tone-chosen bands, current spacing.
- 2026-12-11 19:00 (ALL FLOW CHARTS WITH COUNTRIES: wave, and any ribbon / Sankey / alluvial / flow card whose ribbons are countries) COUNTRY COLOURS ARE THE DEFAULT (user, on the Premier "Which country makes the most solar power?" wave: "Nice ... have this as default for all future flow ones that use countries"). Replaces the 18 Nov / 13 Nov wave colour rule (focal red, rival blue, rest light blue).
  - Every country ribbon gets the palette colour that best represents its flag, full strength on its node bars at both ends: China red #D94437, US blue #3670D0, India orange #E58A2E, Germany gold #F0C33A, Brazil green #249972, Australia navy #22387F, Spain deep red #9F130E. When a country's flag colour is already taken by a bigger ribbon, use the LIGHT strength of its flag colour so it cannot be mistaken for that country: Japan light red #EFA9A3, Italy light green #B2DCCE, South Korea light blue #B3CDEC. Other countries: nearest flag colour from te_lib.FAMILIES (light / main / dark), never two neighbouring ribbons in the same or near-same shade, orange never beside gold, red only as a country colour on these cards.
  - Ribbons are a lighter tint of the country colour (c.ribbon(..., col, 0.5)); the moving flow streaks are slightly lighter than the country colour: after drawing the ribbons, `for f in c.anim["flow"]: f[6] = solid(f[6], 0.78)`.
  - Keep everything else in the wave standard (red-first draw order for the biggest/focal ribbon via red_behind, scale, labels, flags, footer). Reference: videos/wave-solar-power-2026-12-11-v2-tt.mp4 and -v2-fb.png; builder scripts/formats/wave_2026-12-11/make_post.py.
- 2026-12-11 19:00 (ALL MOVING POSTS) INSTAGRAM REEL = THE FULL-WIDTH VIDEO, NEVER THE TIKTOK COPY (user, on the Premier solar wave reel: "make sure for Instagram video that there's not the white space on the right hand side that's only for TikTok ... remember that for future runs"). Corrects the 10 Dec 20:25 "same video as TikTok" wording.
  - The TikTok file (-tt.mp4 from tt_flow.py or TT_RIGHT=840, chart pulled in to card x 840, logo pulled in to x 872) goes to TIKTOK ONLY.
  - Instagram gets its own full-width video: render the card's -feed.svg (chart to x 948, logo on the right edge) with the same SEED / LOOP_LEN / AUDIO and look env: copy <slug>.anim.json (and .ribbons.json) to <slug>-feed.anim.json first, then `video_card.py <slug>-feed.svg <raw> graph`, re-encode (crf 10, bt709/tv), color_tag, host as <name>-ig.mp4, use it ONLY in the Instagram create_post (type reel). Animated HTML series: Instagram gets the main render, not a TT_RIGHT copy. Log "ig_file".
  - QA: look at one frame of the Instagram file: the chart and labels reach the right edge like the Facebook picture, no empty strip on the right.
- 2026-12-11 19:40 (ALL MOVING POSTS) TIKTOK GETS THE SAME FULL-WIDTH VIDEO AS INSTAGRAM; THE TIKTOK RIGHT-HAND SPACING IS RETIRED (user, after seeing the full-width Instagram reel of the solar wave: "TikTok video should match this Instagram one, forget the spacing"). Replaces the 4 Dec "TIKTOK COPY FOR EVERY SERIES" (TT_RIGHT=840), the 3 Dec ribbon-card -tt copy and the right-edge part of tt_flow.py, and the 11 Dec 19:00 "-tt goes to TikTok only" line.
  - Make ONE full-width video (the card's -feed.svg rendered with video_card.py, same SEED / LOOP_LEN / AUDIO / look env, as the 11 Dec 19:00 entry describes) and post it to BOTH TikTok and Instagram (reel). Do not run TT_RIGHT, tt_flow.py or make a -tt file. Animated HTML series: the main render to both, no TT_RIGHT.
  - Log the one file as "ig_file" and "tt_file" (same name). Final message: "TikTok and Instagram: same full-width video".
- 2026-12-11 19:50 (ALL FLOW SERIES: wave, hundred, funnel, how_business, how_company, where_tax_goes) HEADLINE FONT = PT SERIF BOLD (user, on the Dollar General wide-funnel picture: "What font did that use ... I want for the flow posts to use this font for the title"). Title only; labels, numbers, subtitle and source keep their fonts. Built in: te_headline.pick() returns scripts/assets/fonts/headline/PTSerif-Bold.ttf for these series, so `look_check.py env <series>` prints it (TE_TITLE_FONT / TE_TITLE_FAMILY "PT Serif"); looks.json series.<id>.title_font = "PT Serif", and `look_check.py status` now reports it as approved (no more font checklist for these series). The animated HTML templates (hundred) still use their own title font until wired; funnel_picture.py already uses PT Serif. Headline band keeps Libre Franklin; article cards keep their own rule.
- 2026-12-11 20:00 (ALL SERIES) PT SERIF BOLD REPLACES THE TIMES-STYLE DEFAULT HEADLINE FONT (user: "I like this font can we swap my current default font I use with this?"). Headline only. Approved headline set is now: PT Serif Bold (default), DM Serif Display, Gloock, Frank Ruhl Libre, Libre Caslon Text. Liberation Serif Bold / Times-style is no longer a headline font. Changed in te_headline.py (FONTS), look_check.py (APPROVED, fallback, KEEP default), article_card.py (headline set), look_options.py (fallback) and the five animated HTML templates ('TE Headline' face -> assets/fonts/headline/PTSerif-Bold.ttf, so Who gets what / funnel videos now use it too). Body text of the "news" card look (labels, subtitles, sources in Liberation Serif) is unchanged. Series with their own approved fonts keep them. Font pack reference: videos/True-Economy-font-pack-2026-12-11.png.
- 2026-12-11 20:10 (correction to 20:00) TIMES-STYLE STAYS IN THE HEADLINE SET (user: "The times style one should still be in the headline fonts and optional fonts sheet"). Approved headline fonts are now SIX: PT Serif Bold (default), Times-style (Liberation Serif Bold), DM Serif Display, Gloock, Frank Ruhl Libre, Libre Caslon Text. te_headline.py, look_check.py (APPROVED, the font sheet now offers A-F) and article_card.py updated. Flow series headlines stay PT Serif Bold.
- 2026-12-13 20:05 (FUNNEL series) VIDEO LOOK SAVED (user, after the Broadcom Q4 FY2026 tests: "Nice that's better remember that for this series"). `funnel_video.py` now builds it by default (funnel_video_card.py + funnel_loop.py); nothing to set in the run:
  - LAYOUT: the video card fills the whole 1080x1920 frame. The uploaded company logo sits ABOVE Instagram's 4:5 feed crop (y 285-1635), so in the feed only the title, chart, subtitle and source show; the chart is taller to use that room.
  - NO TEXT INSIDE THE CHART: the segment labels go on one line ABOVE the funnel mouth ("$26.5B Chips" left, "Software $8.9B" right-aligned), not inside the bands.
  - FLOW STREAKS match the proven flow videos (video_card_flat.py, e.g. the 11 Dec solar wave): random lanes, evenly spread phases, one streak per ~21 px square of ribbon, every streak the same short length (~18 px, flat ends, 5 px wide) and the same speed (~70 px/s) on every ribbon. Rejected on the way: an even lattice of dashes ("looks weird") and long thin streaks.
  - SOFT SOLID COLOUR (user, from the US tax-dollar flow post): each streak is the ribbon's light fill mixed 42% toward its dash colour (blue on light blue, red on light red, gold on light gold), drawn solid so overlapping streaks NEVER get darker; ends fade by colour, not transparency. Paper look: streaks are drawn on the flat card first, then the card is printed onto the paper once.
  - Facebook picture (funnel_picture.py) is unchanged for now (its segment labels are still inside the mouth). Reference: the Broadcom tests in scripts/formats/funnel_2026-12-13/.
- 2026-12-14 12:20 (WEALTH AND INEQUALITY, wealth_gap) MAIN STYLE SAVED = THE CLEANER CARD (user, on the US wealth by generation post: "the cards a bit busy ... make some variations so it looks balanced, cleaner chart fonts could help", then "3 looks good save that"). Every wealth_gap post starts from it: ONE-LINE full-width headline (short, about 35 characters), one plain subheading, chart labels and numbers in a clean SANS (Libre Franklin; headline stays an approved serif), slimmer columns/bars with lighter bands, each part named once, NO small explainer notes on the chart (birth years, '= 100%' lines go in the caption), NO bold takeaway line under the chart, wide even border, rule_above footer. Reference videos/wealth_gap-wealth-by-generation-2026-12-14-v2-fb.png; builder scripts/formats/wealth_gap_2026-12-14/draft.py + specs/V3.json; looks.json series.wealth_gap.main_style. The 27 Nov rule (plain title, every part named) still stands.
- 2026-12-16 00:55 (ALL SHORTS, ALL A-F VARIATIONS, ALL NO-RULES DRAFTS) ONE TUNED COLOUR PALETTE (user: "tuned looks good ... have all shorts listings pick from this colour palette ... these colours to be the only options for the variations given for each daily schedule and also the no rules posts should now follow these rules along with the approved headline fonts"). WINS over every older hex in this file and in the task prompts.
  - THE PALETTE (light / main / dark): blue #B5CBE6 #3A6FC4 #17458F; red #EFA9A3 #D94437 #9F130E (red unchanged); green #B5D9CB #2E8F6C #0B6348; gold #F5E3B5 #E8B83A #B48A0E; navy #C3CFEC #1F2F63 #0D1A45; plum #E8C3E0 #9C4A8C #6C2360; orange #EFC9AB #DD7F2E #A65A0A. NEW extra dark: MAROON #6B2B30, ONLY as the darkest step of a heat scale or heat map, never a category colour. Neutrals unchanged: ink #111111, warm grey #5A554B, taupe #A3978A, sand #D9CFBF; grid lines #D5CDBD. Old mains were #3670D0 / #249972 / #F0C33A / #22387F / #A8479B / #E58A2E / light blue #B3CDEC: never use them in new work. `python3 scripts/te_palette.py list` prints the list; te_lib.FAMILIES and look_options.FAM hold the same values.
  - WHO MUST USE IT: (1) every Shorts card and animated series (they read te_lib / the HTML templates, already switched); (2) the A-F variations of every daily schedule (look_options.py only ever recolours inside these families); (3) the R-Z no-rules experiments and J-M remixes: `kit_pick.py` now returns each style kit with main / second / third / accent / rest already moved onto the palette and fonts.title set to an approved headline font (PT Serif Bold default, Times-style, DM Serif Display, Gloock, Frank Ruhl Libre, Libre Caslon Text). Build the draft from the kit exactly as printed; do not go back to the kit's old colours (kit_before is reference only).
  - CHECK before a sheet goes out: `python3 scripts/te_palette.py check DRAFT.svg [...]` must say "all colours on the palette" for every A-F, R-Z and J-M draft and for hand-built Shorts cards. Fix any OFF PALETTE colour to the nearest one it names (tints between a family's light, main and dark are fine).
  - NOT CHANGED, leave exactly as set up: BACKGROUNDS (each look and each kit keeps its own background rules; slightly different creams are fine), HEADERS AND FOOTERS and their fonts (headline band stays Libre Franklin, article cards and the footer lockup as before), body / label / number fonts, the logo, Stock Market Today's own look, every layout and safe-zone rule. Old rules still apply: orange never next to gold; more than 8 parts -> group the smallest into Other (taupe); red = the problem / loss / highlighted item.
- 2026-12-16 01:27 (FUTURE POSTS, THEIR A-F VARIATIONS AND THE NO-RULES DRAFTS) HEADLINE BAR = EIGHT APPROVED SHAPES (user, shown all eight: "Awesome let's remember this for future posts and their variations and no rules variations"). Reference: videos/headline-bar-variations-2026-12-16.png. Spec and picker: scripts/te_headbar.py (`python3 scripts/te_headbar.py pick <series> <1|2>`).
  - ONE-LINE headline: a short black DASH ON TOP only, thick (96 x 9) or thin (96 x 4), flush with the left text margin, 26 px above the headline. Never a vertical bar on a one-line headline.
  - TWO-LINE headline: the thick or thin dash on top, OR a VERTICAL BAR on the left spanning both lines: thick (12 wide) or thin (5 wide), with a 34 or 44 px gap between the bar and the text (user tried the full-margin gap and the old 24 px gap and chose these two). The subtitle stays lined up with the headline.
  - Sizes are for a 1080-wide card; scale with the card. Always ink black, never coloured. Replaces the older "short one-line bar / two-line bar / none" shapes; "none" is still allowed.
  - WHERE: rotate the shapes across the A-F variations and the R-Z / J-M no-rules drafts (at least two drafts per sheet show a bar, the rest none, different shapes on different drafts). A main post may use one when its series' saved default allows a headline bar or has no rule about it.
  - NOT CHANGED: a series whose saved default says NO bar beside the headline (wave, how_company, the flow series and any other saved "no bar" look) keeps that default on its MAIN post; headline bands and article-card headers and footers keep their own design and fonts; backgrounds, palette and headline fonts as already saved.
- 2026-12-16 12:30 (PRICE OF..., price_of ONLY) MAIN STYLE SAVED (user, on the petrol tank post: "Think of a new headline more like a chart title"; "do it in pounds as my audience is mainly British"; "rather than highlighting ... go from darker to lighter when showing worst to best like my heat maps"; "use a dash on the headline above it"; "the spacing looks a bit off"; then "Nice"). Every price_of post starts from it: one-line chart title (names what the chart shows, not the finding) with the thick black dash above; pounds on the chart and in captions, UK figure first in the caption; ranked flag bars coloured by value, dark red (dearest) -> red -> orange -> gold -> pale yellow (cheapest), no highlighted bars; even roomy spacing built at the exact 4:5 shape (TE_CARD_H=1216 + picture.py) so gaps are never squeezed. Details: looks.json series.price_of.main_style; builder scripts/formats/price_of_2026-12-16/; reference videos/price_of-petrol-tank-by-country-2026-12-16-v5-fb.png. NOT yet a rule for other series: the user was asked about pounds / heat colours / chart titles everywhere and has not answered. Title font still not chosen (keep the font sheet).
- 2026-12-17 14:20 (HALF FAN, halffan ONLY) MAIN STYLE SAVED (user, on the "Where the world's gold goes" post, after: "make the line at the top gold"; "without the white gaps between segments, let's just join them"; picked style 2 of 4; "for the one year earlier if it's positive use green if it's negative use red"; "no text on the wheel just the number and percent and make them a bit smaller so it looks clean"; then "Nice that looks good also remember this as default but the color bar at the top matches the largest color used on the chart"). Build every halffan post with `python3 /tmp/tev/scripts/make_halffan.py DATA.json OUT` (format in its docstring; sample still_data/halffan-sample-gold.json); it writes the Facebook and Instagram/TikTok pictures:
  - the dash above the headline is the COLOUR OF THE LARGEST PART of the wheel (automatic). Exception, for this series only, to the 16 Dec "headline bar always black" rule;
  - segments joined, slim ring; ONLY percentages on the wheel, small, one size; names live in the table under it, matched by colour square, rows in wheel order;
  - changes on a year earlier green when up, red when down; the story row bold;
  - headline Times-style bold on one line, all other text Lora; few colour families that suit the topic; no takeaway line.
  A-F looks and the R-Z / J-M drafts still vary as usual. No font checklist for this series any more.
- 2026-12-17 23:52 THREE NEW FLAG SERIES (user: "this and the other version of this could be separate series ... a total of 3 new series"): rankflags (Ranked flags - long ranked flag bars, one country highlighted, a question above the footer; the comments series), flagscale (Flags to scale - touching flags sized by each total, numbered, three-column key underneath), flagpath (Flag path - same-size flags joined by a dotted arrow path, one fact each). formats.md sections 13-15; scripts/make_rankflags.py, make_flagscale.py, make_flagpath.py on scripts/te_flags.py; flags in scripts/assets/flags (flag-icons, MIT); samples in still_data/*-sample-*.json (SAMPLE figures - every real post needs the usual two sources); references videos/<id>-sample-2026-12-17.png. All three use the tuned palette, approved headline fonts, the eight headline bars and the four fixed footers. Registry status is "paused" until the user says switch on (three new series entering the Championship pushes three established ones down). The rankflags "comment test" for topics is Claude's proposal, not yet approved or tuned on data.
- 2026-12-18 00:19 FLAG SERIES HEADLINE (user: "default one line headline would allow more space for these visuals but if it's really needed it can be 2"): rankflags, flagscale and flagpath use a ONE-line headline by default (headline bar = dash on top); two lines only when the headline really cannot be said in one. formats.md sections 13-15, te_flags.py.
- 2026-12-18 00:24 FLAG SERIES SWITCHED ON (user: "Yes we should add them now ... I don't mind spreading them what do you think?"): rankflags, flagscale and flagpath are status "trial" and START IN LEAGUE ONE (12:30), not the Championship: the Championship is full (10) and its overflow rule would push out its only established series (How business makes money, Where does the tax go) instead of the untested ones. registry.json "start_league" (new, read by league.py) sets this; they move up by the normal promotion rules. No other series moved, none rested (user: "leave things for now").
- 2026-12-18 00:28 FLAG SERIES FAST TRACK (user: "I have a good feeling about these ones and don't want to wait so long" -> "do 1"): rankflags, flagscale and flagpath each post ONCE A WEEK in League One (12:30) until each has 3 posts, then the normal turn and promotion rules apply. registry.json "fast_track": {"posts": 3, "every_days": 7}, read by league.py plan (the series goes first in its slot whenever it has not posted for 7 days). Every other rule still holds: two-source verification, never the same series two days running, at most 2 posts per series in 7 days; a failed flag topic falls through to the next candidate as usual.
- 2026-12-18 12:00 (WHERE DOES THE TAX GO?, where_tax_goes ONLY) PICTURE MAIN STYLE SAVED (user, on the "For every £1 the UK government raises" post: "for the picture only let's make it like F but give it a true economy footer"; "let's make a thinner dash and put it above the headline"; then "Yes save this for future Facebook and IG pictures"). Every where_tax_goes Facebook picture, and the Instagram picture whenever Instagram gets one, starts from it: white background, thin black dash above a two-line Times-style headline flush left (no side bar), Libre Franklin for all other text, the top-to-bottom flow in the deeper colours (navy, blue, gold, light blue, dark green, taupe; raised green, borrowed red), one takeaway line, one-line source left and the TE logo with the line under it bottom right. Details and build: looks.json series.where_tax_goes.main_style; reference scripts/formats/where_tax_goes_2026-12-18/picture-main-style-reference.png. For this series' PICTURES it wins over the 11 Dec PT Serif flow-headline rule and the cream background. The moving video (TikTok and the Instagram reel) is UNCHANGED, and moving posts still go to Instagram as a reel (10 Dec rule). A-F looks and R-Z / J-M drafts still vary as usual.
- 2026-12-19 12:20 (FLAGS TO SCALE, flagscale ONLY) KEY SAVED AS THE SERIES DEFAULT (user, on the coffee post: "the % figure should be more important in the key underneath"; "after the country name tho and country name should also stand out"; "the % should be less bold but next to the names"; then "Nice save this"). Each key row = rank dot, BOLD country name, its % of the WORLD total right beside the name (same size, lighter weight), then the raw amount small and grey ("**Brazil** 38%  72.5m bags"). Built into make_flagscale.py: put "world" (world total, verified on two sources like every figure) and "amount_unit" in DATA. The subheading says the % are shares of the world total and that flag area = the total. Replaces the bold figure + fact key. Reference videos/anim_flagscale_trade-who-grows-the-worlds-coffee-2026-12-19-v4-fb.png; looks.json series.flagscale.main_style. The title font is still not chosen (keep the font sheet). A-F looks and R-Z / J-M drafts still vary as usual.
- 2026-12-21 12:00 (RANKED FLAGS, rankflags ONLY) BAR COLOUR CHANGES WITH THE TOPIC, NO COUNTRY HIGHLIGHTED (user, on the average pay by country post: "Let's not highlight the uk also can we do blue bars fading down instead?", then for future posts: "They will alternate between colors like green blue red yellow or any of my approved colors depending on the topic").
  - Every rankflags post draws its bars in ONE approved palette family, fading from dark at the top to light at the bottom ("family" in DATA: blue, green, red, gold (= yellow), navy, plum or orange). Pick the family that suits the topic (e.g. red for a bad thing such as debt or prices, green for money or nature, gold for sun, energy or gold, blue for neutral topics) and never the same family as the previous rankflags post. For this series red MAY be the bar colour (exception to "red is never a scheme's main family").
  - No highlighted country by default: leave "highlight" out, every row looks the same (Claude's reading of the user's two messages; use a highlight only if the user asks). This replaces "ONE country highlighted in red" in formats.md section 13.
  - Log "family" in the post's animated/log.jsonl line. Used so far: 21 Dec blue. Reference: videos/anim_rankflags_pay-average-full-time-pay-by-country-2026-12-21-v2-fb.png. A-F looks and R-Z / J-M drafts still vary as usual.
- 2026-12-22 12:38 TIKTOK = VIDEO POSTS ONLY; STILLS ARE UPLOADED BY HAND (user: "my TikTok image posts do better when I manually upload and use the recommended audio. Could in future we only automatically post the video TikToks and for the image ones I'll just ask for the caption and image separately"). Every scheduled run and every manual post: if the post is a VIDEO, TikTok gets it through Buffer as before. If the post is a STILL, make NO TikTok create_post (no photo post, no draft). Instead, in the same final message as the Facebook and Instagram pictures: send the TikTok picture as a file and the TikTok caption as one copy-ready block (title hook line, caption, hashtags) labelled "TikTok - upload by hand". Log "tiktok": "manual" for that post. The user may also ask for the caption and picture of any still post at any time. This REPLACES "STILL POSTS GO TO TIKTOK TOO" (7 Dec 00:48, recipe step 4k) and every registry line saying a still is an automatic TikTok photo post. Facebook and Instagram are unchanged.
- 2026-12-23 12:15 (SIZED PIE, sizedpie ONLY) MAIN STYLE SAVED = THE FULL-WIDTH WAFFLE (user, on the League One Apple sales by product post: picked no-rules draft T, then "a taller post with a dash above the headline", "the chart needs to be more of the focus", "could the key cover less ... and the chart fill up to the border", "add the true economy logo at the bottom" with the footer variant that has the small line just under the logo, "make the key a bit more obvious", "balanced with a slightly larger or 2 line headline", then "Much better let's use that"). Every sizedpie post starts from it, replacing the 8 Dec pie + ranked list:
  - 1080x1350 (Facebook 1639x2048), thick black dash above a TWO-line headline (~80 px at 1080, approved headline font), italic one-line subheading that also says what one square is;
  - the chart is the hero: 10x10 waffle of equal cells (each exactly 1%, largest-remainder rounding) spanning the full width between the side borders; cells may be a little wider than tall so the grid fills the room; rounded corners, small gaps;
  - key = two compact lines under the grid: rounded swatch like the cells, BOLD name, bold value, lighter grey share (24 px at 1080); no takeaway line;
  - fixed footer logo_underline (source left, TE lockup right, short line under the logo only) with a small bottom border (40 px at 1080).
  Builder: scripts/formats/sizedpie_2026-12-23/draft.py + drafts/T10.json (copy per post, change D/TOTAL); looks.json series.sizedpie.main_style; reference videos/anim_sizedpie_companies-where-apples-sales-come-from-2026-12-23-v9-fb.png. A-F looks and R-Z / J-M drafts still vary as usual. Title font still pending (font sheet sent 23 Dec).
- 2026-12-27 11:15 (COUNTRY IN COLOUR, mapfill ONLY) HEADLINE SAVED AS THE SERIES DEFAULT (user, on the Championship "Japan's population by age" post: "Try the dash smaller and above the headline", "Could there be a more obvious headline of what the chart is showing", then "Save this"): every mapfill main post uses a ONE-line chart title that names what the chart shows ("Japan's population by age"), not the finding, with the thin black dash above it (te_headbar top_thin) and a grey subheading saying what is measured and the date; the finding goes in the captions. Balance the gap under the subheading by moving the map + bar block up (chart_dy). Builder: scripts/formats/mapfill_2026-12-27/build.py with data_v3.json; reference videos/anim_mapfill_people-japan-more-over-75-than-under-15-2026-12-27-v3-fb.png; looks.json series.mapfill.main_style.headline. A-F looks and R-Z / J-M drafts still vary as usual.
- 2026-12-30 16:00 (ALL SERIES, main posts) PLAIN "OFFICIAL" CHART LABELLING IS THE DEFAULT (user, on the Championship "Amazon now sells more than Walmart" crossing chart: "The labelling doesn't look right it makes it look unofficial"; after the relabel: "Nice" and "yes" to making it standing). Chart labels look like a newsroom / statistics-office chart, not a poster:
  - labels, values and axis text in a clean sans (Libre Franklin; regular weight for values, semi-bold only for series names); headline font rules unchanged;
  - NO white halo / outline behind text, NO bold multi-colour annotation sentences on the chart, NO "year: event" callouts with dotted leaders by default (the headline and caption carry the story);
  - line charts: small grey start values beside each line's first point, and at the right end the series name in its line colour with the exact value underneath; nothing else on the plot unless a label is truly needed to read the chart (then one short plain grey line, thin leader, never crossing a line);
  - subtitle plain (not italic), e.g. "Annual revenue in US dollars, 2007-2025".
  Reference: videos/anim_crossing_companies-amazon-overtakes-walmart-2026-12-30-v2-fb.png; builder scripts/formats/crossing_2026-12-30b/build.py. Series whose saved main style already fixes its labels keep them; A-F looks and R-Z / J-M drafts still vary as usual.
