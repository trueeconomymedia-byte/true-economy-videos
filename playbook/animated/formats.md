# Chart-format series (user, 6 Dec 2026 23:15)

The user sent 15 reference charts and wants "a separate series each ... with loads of future possibilities ... not too rigid".
So these series are defined by their CHART, not by a topic. Any economic or money subject is allowed if its numbers fit the chart's
"fits when" rule. Ten new still series start in the Championship; four more references became style variants of existing series (end).

## How a run handles a chart-format series
1. Find 3 candidate stories (trending first, then evergreen, then the starter list) whose data fits the "fits when" rule. Pick the one
   a first-time viewer would find most surprising. Same two-source rule as every post; a candidate that fails is replaced, never forced.
2. Build ONE picture, 1080x1350, by hand as an SVG (rsvg-convert to PNG), to the layout below. Until the user has saved a main style
   for the series, use the house look: cream background, palette colours by meaning, headline in the True Economy default headline font, Liberation Serif Bold (Times-style; user 8 Dec 2026), two lines or one, no all-caps, no
   highlighted words, simple one-line subheading, every part labelled directly with name + value, source bottom left, real logo
   (te_logo) bottom right, equal borders. Run caps_check.py. Look at the PNG at full size before sending.
3. Send it with the usual A-F look options and the R-Z / J-M drafts (in style kits). FIRST RUNS ARE THE SAMPLES: the user approves on
   the day. When the user says to save a look as the main style, write it to playbook/league/looks.json series.<id>.main_style
   (what was approved, in words, plus the file name) and follow it from then on.
4. Still series: Facebook, Instagram AND TikTok get the SAME picture (the Facebook PNG, posted to TikTok as a photo post, automatic; user 7 Dec 2026 00:48). No video. [22 Dec 2026 12:38: NOT posted to TikTok automatically any more - the user gets the picture + TikTok caption to upload by hand; league.md 'TIKTOK = VIDEO POSTS ONLY']
5. Log series id, topic, chart numbers and sources as for every still; add the topic to playbook/animated/<id>_bank.jsonl as used.

## Accuracy rules for these shapes (never relaxed)
- AREA carries the value, never the radius or the height of a curved shape. Circle radius = k * sqrt(value). A wedge with a fixed
  angle: outer radius = sqrt(r0^2 + k * value) (r0 = inner hole, 0 if none). A wedge with a fixed radius: angle = share * sweep.
- Print the arithmetic check in the run log (each drawn area / value must give the same k, within 1%).
- Shares must add to 100 (+-0.6) or the picture names the remainder ("Other").
- Pictograms: one symbol = one stated amount, whole symbols plus at most one part-symbol per row, the key printed on the picture.
- Time charts: real yearly/quarterly points, never smoothed or estimated; zero baseline for filled areas and columns.
- If the honest picture is dull or misleading in this chart, the story does not fit: choose another story, not another scale.

## The ten series

### 1. halffan - Half fan (ref: 48% / 36% / 16% half ring)
One total split into 2-5 parts, drawn as a half ring; each part's ANGLE is its share of 180 degrees. Big percentage labels on thin
leader lines. Fits when: 2-5 parts adding to 100, one part clearly the story. Not when: more than 5 parts (use donut), change over time.
Starters: who holds UK government debt; how a UK pay rise is split by tax; US federal revenue by source; who owns US shares;
where a streaming pound goes; UK electricity by fossil / renewable / nuclear; household spending needs vs wants vs saving.
MAIN STYLE (user, 17 Dec 2026): `scripts/make_halffan.py DATA.json OUT` - joined slim half ring, percentages only on the wheel, table underneath with the names,
green/red changes, Lora text, thin dash above the headline in the LARGEST part's colour. This replaces the leader-line labels above. looks.json halffan.main_style.

### 2. wedges - Layered wedges (ref: Denmark / Sweden / Norway, two rings each)
3-5 rivals, each a wedge of equal angle, with TWO numbers each: an inner wedge (then, or part) and an outer wedge (now, or whole),
both area-true from the centre. Fits when: the same two measures for 3-5 comparable players and the gap between the two is the
story. Not when: one number each (use sizedpie), more than 5 players.
Starters: G7 debt 2000 vs 2025; house prices 2015 vs 2025 in five cities; Big Tech revenue vs profit; minimum wage then vs now in
five countries; defence spending 2014 vs 2025; supermarket market share then vs now.

### 3. sizedpie - Sized pie (ref: "Origin of requests", wedges of different length)
4-7 parts of one total, each wedge the same angle, its LENGTH area-true to the value, largest first clockwise, labels inside big
wedges and beside small ones. Fits when: parts differ a lot in size (the biggest at least 5x the smallest). Not when: parts are similar.
Starters: where UK tax comes from; biggest holders of US Treasuries; world's reserve currencies; where Apple's revenue comes from;
UK government spending by department; global arms exporters.

MAIN STYLE (user, 23 Dec 2026): the FULL-WIDTH WAFFLE - 10x10 equal cells (1% each) across the full width, two-line headline with a thick dash, bold two-line key, footer logo_underline; scripts/formats/sizedpie_2026-12-23/draft.py + drafts/T10.json. Replaces the 8 Dec pie + ranked list. looks.json sizedpie.main_style.

### 4. scorewheel - Score wheel (ref: football player polar chart)
ONE subject rated on 5-8 measures, each a wedge whose length is its percentile or score against a named peer group (0-100, rings
at 25/50/75/100, value printed on each wedge). Fits when: every measure can be put on the same 0-100 scale from one source or
ranking, and higher = better is stated (flip and say so where lower is better). Not when: measures cannot share a scale.
Starters: the UK economy against the G7 (growth, inflation, jobs, debt, productivity, investment); a company against its sector
(margin, growth, debt, cash, valuation); a city against others (pay, rent, commute, jobs); a currency's year.

### 5. crossing - Crossing waves (ref: film vs digital camera sales)
Two (at most three) overlapping filled lines over time where one thing overtakes or replaces another; the crossing point is marked
and dated, one short annotation. Fits when: yearly data for both, same unit, a real crossover. Not when: no crossover, shares of one
total (use longview).
Starters: cash vs card payments UK; streaming vs CD/vinyl revenue; coal vs wind+solar generation UK; China vs US car exports;
landlines vs mobiles; online vs high-street share of retail; petrol vs electric car sales in Norway.

### 6. donut - Donut with the total in the middle (ref: 850 tCO2e donut)
One total with 5-10 parts as a ring, the total (number + unit) in the centre, parts ordered largest first, every part labelled
outside with percent + name (group anything under 1.5% into "Other"). Fits when: many parts of one named total. Not when: fewer
than 5 parts (use halffan), parts that overlap.
Starters: where a GBP 100 supermarket shop goes; what makes up a UK energy bill; a pint's price; a Premier League club's costs;
the UK inflation basket; what a US household spends in a year; where a concert ticket's price goes.

### 7. figures - Rows of figures (ref: Isotype "World Imperia")
Counts of people (or homes, cars, jobs) as rows of identical simple figures, one figure = one stated amount, the story group in
colour inside a neutral row; 2-4 rows compare years or places. Fits when: the subject is people or countable things and the share
of a group is the story. Not when: money amounts, more than about 120 figures in total.
Starters: UK workers by sector 1950 vs today; who pays higher-rate tax then vs now; renters vs owners by generation; public vs
private sector workers; share of world population by continent 1950 / 2000 / 2050; millionaires per 1,000 adults by country.

### 8. bubbles - Joined bubbles (ref: "Size matters", most expensive Olympics)
5-10 amounts as circles, AREA-true, one colour, packed so they touch (soft bridges allowed between neighbours), name + value inside
or beside each. Fits when: the same kind of amount for 5-10 named things with a huge range (largest at least 20x smallest). Not
when: values are close (bars read better), more than 10 items.
Starters: biggest bank bailouts; most expensive infrastructure projects; biggest company fines; richest people vs a country's GDP;
biggest IPOs; cost of recent wars or disasters; biggest lottery or sports contracts.

### 9. spread - Highlighted spread (ref: months above the temperature baseline)
A histogram: how many people / years / companies fall in each band, grey columns with ONE part in colour (the top 1%, the last
decade, the UK) and one or two short annotations. Fits when: a published distribution with 15+ bands and a story about where a
group sits. Not when: only an average is published.
Starters: UK salaries and where the top 1% starts; US household incomes; house prices by English local authority with London in
colour; yearly stock-market returns since 1926 with the last decade in colour; inflation by month since 1990; company sizes by staff.

### 10. stackcols - Stacked columns (refs: Economist "populists", "Web traffic")
A total and its mix as stacked columns, one per year or per category (6-40 columns), 2-5 layers, the story layer at the bottom in
the strongest colour, zero baseline. Fits when: both the total AND the mix matter. Not when: only shares matter over 60+ years
(use longview), or only the total matters.
Starters: UK tax take by type since 2000; a company's revenue by segment per year; UK energy by source per year; government debt
by holder; jobs by sector per decade; car sales by fuel type per year; streaming subscribers by service.
MAIN STYLE (8 Dec 2026): scripts/make_stackcols.py - one story layer + grey rest, key top left, end labels, 3:2 landscape, 24-40 columns (feedback.md 2026-12-08 21:15).

## Style variants added to existing series (the four references that matched a series we already have)
Recorded in looks.json series.<id>.style_variants. A variant may be used as one of the A-F options or drafts; it becomes the series'
main style only when the user saves it.
- mapfill: DOT MAP - the country's outline filled with a grid of equal dots, coloured in horizontal bands by share (dots counted so
  each band has its share of all dots, within 1 dot), legend entries placed beside their band.
- longview (now also covers the old worldshares and onevsrest stories): HIGHLIGHTED STACK - stacked area with the story layer(s) in
  colour, everything else one grey layer, a dashed "half of the total" line, direct labels with value + share at the right edge.
  HIGHLIGHTED LINES - one coloured line among grey lines, end labels with name + value, one dated annotation.
- wave / hundred / how_company / how_business (flows): TINTED FLOW - tinted paper page, source column left and target column right,
  ribbons that blend from the source colour to the target colour, value before the name on the left and after it on the right.
- SHARED (any card or still series whose data is a change over time with rises and falls): UP-DOWN RUNNING LINE - line green where it rises
  and red where it falls, faint green fill under rises, faint red wedge below a dotted line at the previous peak, each period's change in full
  as a small figure under its period name, no floating labels. looks.json shared_style_variants.running_line; builder
  scripts/make_post_trend_line.py; SQUARE 1080x1080, one-line full-width headline, small footer; reference
  videos/running-line-reference-square-2026-12-07.png (user, 7 Dec 2026; replaced the first 4:5 version).
  RUNNING-LINE CONDITION (user, 7 Dec 2026 night): only when the start point means something (start of the year, a peak or low, a policy change,
  a named event) and the subtitle says why; never an arbitrary recent month. Monthly data releases (jobs, CPI, monthly GDP, retail sales) use
  columns of each period's change over the last 12 periods instead (latest highlighted, negatives red, dotted 12-month average). feedback.md 7 Dec night.

### 11. mirror - Mirror totals (ref: The European Correspondent "Kyiv aid, Moscow cash"; user 8 Dec 2026)
Two RUNNING TOTALS in the same unit over the same months/quarters: one grows UP from a middle axis, the other DOWN, on ONE scale (equal
units per pixel above and below), one thin column per period, end totals written at the right of each pile, side labels above/below,
years between the two axes. The top pile may be stacked (e.g. petroleum inside all fossil fuels). Script: scripts/make_mirror_totals.py.
Fits when: two flows that answer each other ("paid in vs paid out", "bought vs sold", "given vs taken back"), monthly or quarterly data
from one official source for both, and the story is the size of the gap building up over time. Not when: the two are different units,
yearly data with fewer than ~16 periods (use crossing or bars), or one flow is a share of the other.
Starters: US imports from vs exports to China (sample); UK government interest paid vs defence spending; EU payments for Russian energy
vs aid to Ukraine; tariffs collected vs farm bailouts paid (US); Bitcoin ETF inflows vs outflows; UK student loans lent vs repaid;
mortgage lending vs repayments; Premier League transfer fees paid vs received; net migration in vs out; oil revenue vs spending (Saudi).
Data: monthly series by file (FRED, ONS, Eurostat, Treasury) through the GitHub request (feedback.md 8 Dec... 2026-12-07 22:20); check year
totals against the second source (e.g. Census annual tables) within 1%. Headline says who and what with the ratio or gap in plain words.

### 12. rankmap - Ranked map (ref: Visual Capitalist "Europe's government debt"; user 10 Dec 2026 22:08)
10-30 COUNTRIES RANKED by one measure: bars on the left (name, rank circle, bar, value), the SAME heat colours filling a map of the
region bottom-right with each country's rank number on it, so people find their own country by name or on the map. MAIN STYLE (user 11 Dec 2026): plain bars (no grey track, 11 Dec 01:54) + grey rank
numbers, RAISED map with rank circles, colour BANDS chosen by the data's "tone": bad (default, mostly reds/oranges/yellows, green only for
the very lowest), mixed (green -> red), neutral (blues); "reverse": true when lower is worse. Never round bars + orange gradient (too close
to the reference). Script: scripts/make_rankmap.py
(any region: "region": [lon0, lon1, lat0, lat1]; Europe default). Non-ranked land pale grey.
Fits when: one comparable measure for many neighbours from ONE official source (Eurostat, OECD, IMF, ONS regions...), the ranking is the
story, and the region forms a compact map. Not when: under 10 countries, mixed sources/years, or spread-out countries (use bars).
Starters: government debt % GDP (Europe); minimum wage; average rent or house price to income; energy prices for households; income tax
on an average worker (OECD Taxing Wages); unemployment / youth unemployment; inflation; pension age; home ownership rate; GDP per person;
US states (region box over the US) for taxes, wages, house prices.
Data: two sources for every figure as always (e.g. Eurostat table + national statistics office); state the period in the subheading;
ranks on unrounded values. Headline asks or states who is top in plain words.

### 13. rankflags - Ranked flags (user 17 Dec 2026 23:52; idea from a long "time to relax" country ranking: "great for getting comments")
15-30 COUNTRIES RANKED by one everyday measure: rank, flag, name, bar, value on every row; bars fade dark (top) -> light (bottom) in ONE palette
family chosen by the topic and different from the last post (blue, green, red, gold, navy, plum, orange); NO country highlighted (user 21 Dec 2026); a bold question above the footer ("Where does your country rank?") and the
same question ends every caption. Script: scripts/make_rankflags.py. Reference: videos/rankflags-sample-2026-12-17.png.
TOPIC = THE COMMENT TEST (proposed by Claude 17 Dec, NOT yet tuned on our own comment data - the weekly brain review should track
comments per post and reweight): score each candidate 0-2 on (1) PERSONAL - about the viewer's own life (time, pay, rent, holidays,
tax, retirement, commute), not the economy in general; (2) MY COUNTRY IS IN IT - 20+ countries including the UK and US and the big
audience countries; (3) A SURPRISE in the order; (4) ARGUABLE - people can say "not where I live"; (5) ONE SIMPLE NUMBER (hours,
days, pounds, %). Post the highest scorer (7+ of 10) that verifies. "GDP growth" fails 1 and 4; "paid holiday days" passes all five.
Fits when: one comparable measure, one period, ONE official source for all rows (OECD, Eurostat, World Bank, ILO) + a second source
check. Not when: under 15 countries (use bars), mixed years, or a measure that needs explaining.
Highlight: leave "highlight" out unless the user asks (21 Dec 2026). Ties share a rank. Flags: ISO two-letter "code".

### 14. flagscale - Flags to scale (user 17 Dec 2026 23:52: "the flag visual bit all slightly touching ... a key underneath")
10-25 countries as ONE block of touching flags: each flag's AREA is its share of the total, a rank number on each flag, and a
three-column key underneath (rank, country, bold figure, optional 1-2 word fact under a small column label, e.g. TOP EXPORT).
Script: scripts/make_flagscale.py (tries several layouts and keeps the one that crops the flags least).
Reference: videos/flagscale-sample-2026-12-17.png.
Fits when: the numbers are TOTALS that add up and the size gap is the story (exports, GDP, reserves, output, spending). Never for
rates, averages or per-person figures (area would mean nothing - use rankflags). Top 20 reads cleaner than 25 when the tail is small.
The subheading must say that the flag's area shows the total. Two sources for every figure AND every fact.
KEY = MAIN STYLE (user, 19 Dec 2026): rank, bold country name, lighter % of the world total right beside it, raw amount small and grey.
Set "world" (the verified world total) and "amount_unit" in DATA; the script does the rest. This replaces the bold-figure + fact key above;
the old key is only for a total with no verified world figure. looks.json flagscale.main_style.

### 15. flagpath - Flag path (user 17 Dec 2026 23:52: "the same size with some line of arrows going between them")
A top 15 / 20 / 25 as SAME-SIZE flags in rows of five, joined in rank order by a dotted ink line with arrowheads that snakes from
row to row; under each flag: rank, country, bold figure and ONE short fact line. Script: scripts/make_flagpath.py.
Reference: videos/flagpath-sample-2026-12-17.png. Our own look - never the reference's solid numbered snake.
Fits when: every country also has a fact worth reading (top export, biggest company, main industry). Not when there is no fact per
country (use rankflags) or the size gap is the story (use flagscale). Rows in multiples of five. Two sources for figures and facts.
flagscale and flagpath may cover the same kind of topic but never the same topic within 56 days of each other.
HEADLINE for 13, 14 and 15 (user 18 Dec 2026 00:19): ONE line by default so the visual gets the room (short and plain, about 32
characters or fewer; the script shrinks it to fit, never below 40 px); two lines ONLY when it really cannot be said in one.
