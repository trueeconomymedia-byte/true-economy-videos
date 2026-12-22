# Still chart cards for the 5pm Daily Post (user-approved 29 Nov 2026)

> **1 Dec 2026 (user): LOGO** = circle logo centred on the two-line title with a small stacked "True / Economy" beside it (text as tall as the white E, 7 px gap), at the chart's right edge. Default in still_chart.py; see feedback.md 1 Dec 2026 (night) "STILL CARD LOGO".


> **1 Dec 2026 (user): SOLID LOOK IS THE DEFAULT** for every series here on every platform: flat cream (user sample #FAF7F0), flat ink, no paper texture (anim_shared/ink.py, TE_SOLID=0 restores the paper only if asked). See playbook/feedback.md, 1 Dec 2026 "SOLID LOOK IS THE DEFAULT". QA: any visible paper grain is a defect.

Four series of STILL chart cards share the 17:00 slot with the animated series. They use the same card template, paper and
music library as the 7:30pm Daily Post, as a 10-12 second looping video. The looks were approved by the user from example cards
(playbook/animated/still_examples/*.json are those examples: SAMPLE DATA, never post them). They are original True Economy
designs: never copy another publisher's chart, artwork, wording or logo; build every card from the primary data.

| id | Name | What it shows | chart type |
|---|---|---|---|
| onevsrest | One vs the rest | one country or company against everyone else, over time (two layers) | one_vs_rest |
| bycountry | Country by country | the same breakdown for 6-10 countries, every bar adds to 100% | bars100 |
| worldshares | Shares of the world | how a world total splits between the big players over a few decades | shares |
| longview | The long view | a long, year-by-year history (60+ years) of the big players' shares, with 2-4 dated event markers and no "rest" layer | shares + events + partial |

## 1. Accuracy (never relaxed)
- Every number comes from a named primary source and is checked against a second page; `sources` in data.json lists 2+ URLs and
  `period` says exactly what years / release. One definition and one unit for every series on the card.
- A time series is used EXACTLY as published: every year from the source, never smoothed, never interpolated, never estimated.
  If a year is missing in the source, start the chart later or pick another topic. Spikes and dips are the point of longview.
- Shares must add to 100 in every year / row (the script checks +-1.5 and stops with exit 4). Work out "Rest of world" /
  "Other" by subtraction IN CODE from the source's own world total; never type it. Never mix two sources inside one layer.
- longview has NO "rest of world" layer (user, 29 Nov 2026: "it would look better without it"): set "partial": true and draw only
  the named players, each at its true published share of the world total. The layers then add to less than 100 and the jagged
  top edge is their combined share; the subtitle must say "share of the world's ..." so nobody reads it as a full 100%.
  worldshares, bycountry and onevsrest keep their full totals (the user approved those as they are).
- Changing borders (USSR / Russia, Germany before 1990, EU membership): use the source's own grouping and say so in the
  subtitle or a note; never stitch two definitions together without saying so.
- longview events: only real, dated, uncontested events that genuinely bear on the chart (a war's end, an oil embargo, a
  country joining a trade body). 2-4 of them, label at most 24 characters, each checked on a second source. Neutral wording.
- The headline, footer and any note must be literally true of the numbers drawn. No verdicts, no blame words.

## 2. Build
1. Write data.json exactly as the docstring of scripts/still_chart.py describes (read its first 30 lines).
2. `cd /tmp && python3 -I still_chart.py data.json /mnt/user-data/outputs/<slug>.svg` (exit 4 = data problem: fix it or move on).
3. Render `rsvg-convert -w 1896 -b '#FAF7F1' <slug>.svg -o /tmp/check.png` and LOOK: nothing clipped or overlapping, every label
   readable, side labels not colliding, colours distinct between neighbours, numbers match data.json.
4. Colours: see "Card style v2" below (main True Economy colours, placed by meaning by the builder; leave "colour" out).
   Taupe or sand for "rest of world" / "other". Never two neighbouring parts in near-same hues.
   Red here is a colour, not a "problem" marker, so do not also use red for a gap on the same card.
5a. bycountry row labels (user, 30 Nov 2026): the country name sits right next to its flag, left-aligned (not right-aligned against
   the bar). still_chart.py does this itself; keep it for every Country by country card.
5. Fixed design: headline on two lines (each 30 characters or fewer) with the gold marker, no bar beside it; subtitle says
   what is measured, the unit and the years; footer = one plain-words takeaway; source line. Never redesign the chart types.

### Print finish: clean (user, 29 Nov 2026, "Let's do C")
The four still series use a CLEANER print finish than every other series: almost flat colour and crisp text, with only a faint
paper shading so it still sits on the paper (no ink speckle). still_chart.py sets this itself ("ink_clean": 1 in the
.anim.json that video_card.py reads); never remove it and never apply it to the animated series or the 7:30pm cards.

### Keep the data (1 Dec 2026)
After a still card is scheduled, save its verified data file as `playbook/animated/still_data/<slug>-<YYYY-MM-DD>.json` (same commit
as the log line), so the card can be rebuilt or restyled later without fetching the figures again.

### Never smoothed (user, 1 Dec 2026: "not smoothed ... but it needs to be accurate")
Area charts are drawn point to point from the source's own figure for EVERY year, so real bumps and dips show (a crisis year,
a strike, a pandemic). still_chart.py refuses years with gaps and values that look filled in by a straight line. Never thin the
years, average them, round them into a curve or fill a missing year: if a year is missing in the source, use another source
that has it or choose another idea. Only when the source itself publishes every N years, set "source_step": N and say so in
the subtitle.

### Card style v2: "the chart is the hero" (user-approved 1 Dec 2026; all four series)
Built into still_chart.py; never work around it.
- TITLE: small (60 px on the 948 canvas, about two thirds of the Daily Post headline), two lines, in the long-form video chart
  title font (Times-style bold serif = scripts/assets/LiberationSerif-Bold.ttf) with the subtitle in its italic. NO gold marker
  on these four series (the third item of "title" is ignored). The chart starts right under the subtitle.
- LOGO: the True Economy "TE" mark in a black circle (scripts/assets/te_logo_circle.png), top right, set in from the edge.
- LABELS: small and light so the colour areas lead. NO flags anywhere. Area charts: right-hand labels are stacked (share on top,
  name under it) so the chart is wider. Event markers: year + label centred above their own line.
- BARS (bycountry): clear paper space between the rows; the colours inside a row TOUCH (no white line between parts); the bars
  start right after the longest country name. KEY: one line sitting exactly over the bars (first swatch on the bars' left edge,
  last word on their right edge); two lines in aligned columns only when the words cannot fit.
- COLOURS: always the same set, the main True Economy colours in order (blue, red, teal, gold, then navy, light blue ...), one
  per part, taupe for "rest / other". The builder decides WHICH part gets which colour: the best match to the country or thing
  (US blue, China red, Russia red, Saudi Arabia green, Middle East gold, coal navy, nuclear gold, hydro blue, wind & solar green;
  table MEANING in still_chart.py) while keeping similar colours apart. Leave "colour" out of the data; add a new country or
  thing to MEANING only with colours from this palette.
- CLOSEST COLOUR (user, 1 Dec 2026, after China came out blue on a One vs the rest card: "choose the closest color in my palette
  that best represents what it's covering"): every part, on every still card (also a single focus layer), gets the True Economy
  colour closest to what it shows (China red, US blue, coal navy ...), never just "the next colour in the list". still_chart.py
  does this (each part's nearest main-family colour from MEANING always enters the set). QA: check every part's colour fits its
  meaning; a country or thing missing from MEANING is added there before the card is made.
- CENTRED CHART (user, 1 Dec 2026: "too much space to the left, can it be centred"): the axis numbers start at the card's left
  edge (in line with the title and footer) and the chart fills the width to the right edge; no empty left margin. Built into
  still_chart.py for One vs the rest; QA every still card for an empty margin on either side.
- STRETCHED TO THE TITLE AND LOGO MARGINS (user, 2 Dec 2026, on the nuclear long-view card: "the chart needs stretching out to
  match the margin of the title and logo"): area charts (worldshares, longview) put the left share labels at the title's left edge
  (x 0) and end the right-hand labels at the logo's right edge (x 948); the plot fills everything between. Built into still_chart.py
  shares(); QA: chart block lines up with the title on the left and the logo on the right.
- REST LABELS + DOTTED 100% LINE ON THE LONG VIEW (user, 2 Dec 2026: "it needs something that says Rest so that chart isn't
  misleading", then "with a dotted line? And also on the left axis"): longview keeps NO rest layer, but the chart now always runs to
  100%, a grey dotted line marks 100% (the world total), and the empty paper between the layers and that line gets a grey label
  "<100 - named players>%" / "Rest" on BOTH sides (first year on the left, last year on the right). Built into still_chart.py
  (partial charts); QA: dotted line present, both Rest numbers = 100 minus the named players' total that year, no collisions.
- LONG VIEW PLAYERS + AXIS + EVENT LABELS (user, 2 Dec 2026): "Rest" is only for small or unknown contributors, so add every
  giant that fits (up to 8 layers) until no single country left in Rest is big; name every layer (right label, or a "notes" label
  inside it when it is too thin at the end, e.g. "Germany"); when a border changes (USSR to 1984, Russia from 1985) use the
  source's grouping, name the layer "USSR/Russia" and say so in the caption. The bottom axis shows round years at EQUAL steps
  (1970, 1980 ...), each centred with a small tick (built into still_chart.py xlabels, every chart type). Event labels on partial
  charts sit higher, clear of the dotted 100% line (built in). Pick colours by meaning by hand when the builder clashes.
  RIGHT AXIS (user, 2 Dec 2026): EVERY player has a right-hand label (smaller type: share 19, name 16), even under 2%; a thin or
  finished layer (e.g. Germany 0%, Britain 1%) gets a small ink leader line from its last visible point to its label; long names wrap
  with "\n" in "short" (e.g. "USSR/\nRussia"); the plot widens to the narrower label column. Keep an inside name note where a
  layer is big early on (e.g. "Britain" in its 1960s block) AS WELL AS its right label (user, 2 Dec 2026). Right labels under 2%
  show one decimal (Britain 1.4%, not 1%); exactly 0 stays "0%" (built in). A leader line is also drawn for ANY label pushed away
  from its own layer (e.g. Japan 3%) so every label clearly points at its colour (built in).

- STACKED RIGHT-HAND NAMES ON EVERY AREA CHART (user, 3 Dec 2026, on the gas-by-region card: "Central America and North America text can
  be stacked so that the chart can be made wider"; user approved the builder change): long names wrap with "\n" in "short" on full-share
  charts too (e.g. "North\nAmerica", "S. & Central\nAmerica"); the label column is sized by its longest LINE, so the plot widens. Built
  into still_chart.py shares(). Wrap any right-hand name of two or more words that is wider than the share above it.
- LABELS LEVEL WITH THEIR OWN LAYER (user, 3 Dec 2026: Europe / S. & Central America labels had slid down onto the blue layer, "shift
  these up so it's clear"): crowded right-hand labels are spread evenly around their layers' centre (not only pushed downwards), and a
  wrapped label is lifted so its share and first name line sit on its layer. Built into still_chart.py; QA: each share number sits
  level with its own colour, never over the layer below.

## 3. Video: 10-12 seconds (user rule)
- Music: choose a track from loops_index.json by mood as the Daily Post does, download it, then SEARCH for a longer loop:
  `python3 /tmp/loop_music.py /tmp/track.mp3 /tmp/loop.wav /tmp/loop.json --min 6 --max 10`. Use it if "score" in loop.json is
  0.80 or more. Otherwise try the next ranked track (up to 4 tracks). If none reaches 0.80, take the best 5-6 s loop
  (`--min 5 --max 6`) and play it exactly twice: `ffmpeg -y -stream_loop 1 -i /tmp/loop.wav -c copy /tmp/loop2.wav` (LOOP_LEN =
  twice its length). Never the same track as the previous 5pm or 7:30pm post. If music fails entirely, a silent 11 s video.
- `cd /tmp && SEED=<YYYYMMDD mod 1000> LOOP_LEN=<length> AUDIO=/tmp/loop.wav python3 -I video_card.py <slug>.svg /tmp/<slug>-raw.mp4 graph`
  (the card style comes from playbook/style.json; the chart is still, nothing moves), then the final encode at `-crf 18` and
  `python3 /tmp/tev/scripts/color_tag.py <final>` exactly as feedback.md says for cards.
- QA: 2160x3840 h264 (the size in feedback.md's newest OUTPUT SIZE entry for cards), 10-12 s, bt709 / tv label, audio present.
  Look at 2 frames at full size.
- YouTube copy for the user: the same mp4, plus a PNG of the first frame as the thumbnail.

## 3b. What fits each series (check before adding an idea to a bank)
| Series | Fits | Does not fit |
|---|---|---|
| onevsrest | ONE player that has grown (or shrunk) to rival everyone else combined; a yearly amount in real units (tonnes, barrels, $, people) for 25+ years; the player and the world total from the same source | several players of similar size (use worldshares); a share that never passes about a quarter of the total; fewer than 15 yearly points |
| bycountry | ONE latest-year breakdown into 3-6 parts that add to 100%, the same definition for 6-10 countries from one cross-country source (OECD, IMF, Eurostat, IEA, World Bank) | change over time; national sources with different definitions; more than 6 parts |
| worldshares | a world total split between 4-6 big players plus the rest, yearly for 20-50 years, where the order visibly changes | a split that barely moves; one dominant player (use onevsrest) |
| longview | 60+ years of yearly shares for 3-5 big players with real turning points, each tied to a dated event (war, embargo, crisis, new technology) checked on a second source; no "rest" layer | short series; smooth trends with no turning points; events that are only guesses at the cause |
All four: purely economic or money-related subjects, a named primary source with every year published (never estimated), and a
picture a first-time viewer understands in one sentence. If an idea fits two series, give it to the one whose picture is more surprising.

## 4. Choosing and captions
- Each series has an idea bank (playbook/animated/<id>_bank.jsonl). Each morning add up to 5 new ideas per series, re-score
  the unused ones out of 100 (surprise of the picture 30, data strength and freshness 30, topical today 20, broad interest 20)
  and take the best that can be fully verified. Mark used / rejected with the reason.
- Cross-series rule: no subject already covered by any 5pm or 7:30pm post in the last 14 days.
- Captions as for the other series (TikTok hook under 90 characters; Instagram at most 5 hashtags; Facebook a news-article
  caption of 900-1,300 characters naming the source, period and the main figures). The chart is visible at once, so the hook
  is the surprising fact or the question; no financial advice, no verdict on a country.
- File name when hosting: `videos/anim_<id>_<episode>-<slug>-<YYYY-MM-DD>.mp4` (the "anim_" prefix is how the weekly ranking
  knows it belongs to the 5pm schedule).

## 5. Country in colour (series id mapfill; user 6 Dec 2026)
An economic statistic about ONE country given as one or more percentages (at least one), drawn as the country's own map filled with
straight horizontal bands, one per share, top to bottom, largest first. Each band covers exactly its share of the country's AREA
(make_mapfill.py cuts the outline by area and prints the check). One percentage: add "rest" so the remainder is a plain grey band.
- Layout (user's references: a filled-region chart + a big-title map post): big two-line title (sized to fit), simple one-line
  subheading under it, labels coming off the right side with thin leader lines ("30.4%" big, name under it), source bottom left,
  True Economy logo bottom right. No all-caps. Colours from the palette, one per share, by meaning where it has one.
- The bands show the SHARE, not where things happen: never pick a topic where a band could be read as a real region (e.g. a regional
  split of the same country); prefer national totals (where power comes from, where tax goes, what households spend, who owns homes).
- Data: national statistics office or the government department as the primary source + a second source; percentages must add to 100.
- `python3 /tmp/tev/scripts/make_mapfill.py data.json <slug>` -> <slug>.png (1080x1350 Facebook/Instagram picture; "paper": true for the
  paper background option). Countries use Natural Earth names ("United Kingdom", "United States of America", "Germany"...).
- Still series: the same picture goes to Facebook, Instagram and TikTok (TikTok photo post, automatic; user 7 Dec 2026), no video. [22 Dec 2026 12:38: NOT posted to TikTok automatically any more - the user gets the picture + TikTok caption to upload by hand; league.md 'TIKTOK = VIDEO POSTS ONLY'] Look options / style experiments as for every still.

### 5a. Country in colour MAIN STYLE: map + 100% bar (user, 7 Dec 2026: "Perfect", "Nice all done")
Build every Country in colour post with `python3 /tmp/tev/scripts/make_mapfill_bar.py data.json <slug>` (same data as make_mapfill.py):
the banded map plus a 100% bar to its right split by the same shares; a dotted arrow from each band (its area-middle) to the middle of its
OWN bar section; labels beside the bar sections, vertically centred, long names stacked with "\n" (e.g. "Overseas\ninvestors"); the
map + bar + labels block at 90% size, centred, then nudged 22 px right and 32 px up so it sits on the visual centre (not the measured
centre). QA: the bar check and the area check must both print the same cumulative shares; every arrow starts on its own band and ends on
its own bar section; nothing touches the title, source or logo. Reference: videos/anim_mapfill_money-who-owns-uk-shares-2026-12-07-v2-fb.png.
