# Funnel series (approved 10 Nov 2026)

Look: full paper background, big Lora title at the top with the gold marker, money pours from a full-width funnel
mouth down a flow chart; costs peel off to the right in red, money joining (e.g. borrowing) comes in teal, the
final stream turns gold and the answer lands in a gold box; the camera follows each step, then pulls back to the
whole chart. Calm news-style sound (quiet swooshes, clear counter ticks, warm piano reveal). 30-36 s.
VIDEO (user 10 Dec 2026 20:38, replaces the count-down build): `python3 scripts/funnel_video.py data.json OUTDIR SLUG` (env AUDIO=loop.wav)
-> SLUG-auto.mp4: the wide-funnel STILL with money flowing down every ribbon, 6 s seamless loop, 1080x1920; paper or flat by coin flip;
company logo centred above the centred title, subtitle under the chart, small source + TE, NO footer lockup; EVERYTHING (logo included)
inside Instagram's 4:5 centre crop (y 285-1635) so it shows in feed and Explore. Posted to TikTok + Instagram (reel); Facebook gets the
funnel_picture.py still. Same data.json as before.
UPDATED 13 Dec 2026 (user approved, feedback.md 2026-12-13 20:05): full 9:16 card, logo ABOVE the 4:5 crop, segment labels ABOVE the mouth, streaks like the other flow videos in a soft solid shade (overlaps never darker). Built into funnel_video.py. The old count-down renderer below is retired (use only if the user asks):
Old renderer: `python3 scripts/funnel_short/funnel_short.py data.json OUTDIR SLUG` (read its docstring for the data
format). Never change the look, timing or sound inside the renderer; only the data changes.

OPENING AND MONEY BAR (user default 11 Nov 2026, renderer default; never override): ONE video for every platform. It
opens fully zoomed out (the whole chart, answer hidden, under the hook title) and zooms in from the very first frame
(no still moment), lands just above the funnel mouth so the top segment labels are readable, drifts slowly over them
(~1.5 s), then moves down to the first stage. As it moves, the hook title is pushed up and fades out, and the MONEY BAR
takes its place: the running amount ("$92.3B in", "$62.6B left") in big ink type over a short thick bar that starts
all gold and turns dark red from the right as each cost is taken. A band of clear paper separates the bar from the
chart. No black pill. At the end it pulls back to the whole chart and the answer title. Buffer cover = thumbnailOffset 33.
FLOW (user default 11 Nov 2026): the flow pieces are released from the TOP of each stream when it opens and swarm down
(the funnel is empty when the zoom lands - with its top edge close under the title, no big gap - then fills from
under the segment labels); the zoom-in never stops - it keeps
closing in slowly over the segment labels, then curves straight on into the first stage (no still moment anywhere at the
start). The source line is hidden on the opening frame and shown on the final wide shot.
Flow pieces: twice the original density, each piece a slightly different length and speed so it reads as a real
flow (dash_density 2, dash_vary true: the renderer default).

FONTS (user, 29 Nov 2026): this series keeps its ORIGINAL type, Lora Bold titles with Inter labels, values, counter and source
line (not the textbook Lora-everywhere type the other series use). Never switch it to Lora labels.

## Writing the data (all episodes)
- The story is always: a starting amount -> pieces taken off (or added) -> what is left, which is the payoff.
- 1-5 steps. Merge small items into one step called "Everything else" or "Other costs"; 3-4 steps is best.
- Every `val` must be the amount left after that step and above zero; the renderer refuses numbers that do not add up.
- headline_q asks the question with the starting number marked gold; headline_a answers it with the payoff marked.
  Each line fits about 22 characters at full size (longer lines shrink automatically, keep them short anyway).
- final.text is the payoff in the gold box; final.tease/tease_sub hide it for the cold open and the thumbnail.
- Plain words for every label; British spelling; currency symbol of the country.
- Every number: a named primary source plus a second source, dated; compute derived numbers in code.

## Episodes

### earnings: How much did [Company] keep?
- Data: the company's latest quarterly earnings release (GAAP), checked against the 10-Q/10-K or a second reputable
  source. Use the COMPANY data format (make_flow.py keys) and always include the reported totals gp, op, pbt, ni.
- Eligible: a company that reported in the last 10 days with a profit at every stage (the renderer exits 3 for
  losses: try the next company). Never the same company and quarter twice in this series. If the Daily Post task
  made a "How X makes money" card for the same company and quarter in the last 7 days (playbook/log.jsonl), choose a
  different company.
- Prefer household names and the biggest movers of the week. Segments: up to 3 bands (the two largest + Other).
- Logo: only if the user has added one at scripts/assets/logos/<company>.png (logo_key = company name). Never draw,
  download or recreate a company logo.

### salary: Where your salary goes
- Data: official tax rates for the current tax year (GOV.UK income tax and National Insurance rates; IRS brackets,
  Social Security and Medicare for the US; the official tax authority elsewhere). Compute the deductions in code and
  check the take-home against a second source (an established take-home pay calculator).
- Variants: country, salary level (e.g. the national median, £30k, £50k, £100k), a named job using an official pay
  figure (e.g. a nurse's band from NHS pay scales). Say which tax year and assumptions (e.g. "England, no student
  loan, 5% workplace pension") in the source line.
- Steps: income tax -> National Insurance (or Social Security + Medicare) -> pension -> student loan (if used);
  final = take-home. pill {"in": "earned", "left": "left"}; share {"style": "pct", "of": "pay"}.
- Freshness: new tax year (6 April UK), Budget changes, or a salary statistic in the news.

### government: Where the government's money went
- Data: ONS Public sector finances (monthly, UK) or the US Treasury Monthly Treasury Statement; cross-check with the
  OBR or CBO monthly review. Use the latest month (or the fiscal year to date when clearer).
- Shape: start = tax and other receipts (segments: the 2 biggest taxes + Other); a teal gain step for borrowing
  when spending exceeded receipts; then spending peels (largest first, max 4 including "Everything else"); the final
  gold amount is the most striking line (often debt interest). Make sure the steps add up exactly.
- Eligible: a new monthly release in the last 10 days that has not been covered.

### price: What's really in the price
- Data: US gasoline (EIA "Gasoline explained" price components, monthly), UK petrol and diesel (fuel duty and VAT
  from GOV.UK plus the latest pump price from the RAC or the government's weekly road fuel prices), UK energy bills
  (Ofgem price cap breakdown, quarterly). Other everyday items only with an official or industry breakdown.
- Steps: taxes first, then the other parts; final = the striking part (e.g. "only 52p is the fuel itself").
- Eligible: new data (new price cap, a big pump-price move, a new monthly EIA breakdown).
- USER RULE (25 Nov 2026): a price episode only works when it shows WHERE THE MONEY GOES and WHO KEEPS WHAT (e.g. the
  bill split into wholesale, networks, policy costs, supplier costs and profit, VAT). Never use the funnel to split a bill
  by usage vs standing charges, or to show a price RISE (both were tried on the Jan 2027 energy cap and the user found
  them unclear). If the official cost breakdown cannot be verified today, skip the price episode.

### household: Where the average household's money goes
- Data: ONS Family Spending (UK, annual) or BLS Consumer Expenditure Survey (US, annual), plus the matching income
  figure from the same release; cross-check totals with a second official table.
- Shape: start = average income; steps: taxes -> housing -> food -> transport -> everything else; final = what is
  left to save (if it is not above zero, use a different income group or tell the story with spending only).
- Variants: income groups (lowest vs highest fifth), regions, countries.

### news (bonus): a money story from today's news
- Only when today's news has a real money flow that fits the funnel (a Budget measure applied to a salary, a record
  fine split, a big deal or bonus pool, a government package). Needs score 75 or more, two sources, and must be
  explainable in 3-5 steps. If in doubt, skip.

LOGO (user, 14 Nov 2026): when the user has supplied scripts/assets/logos/<company>.png, the renderer lays it ONCE, centred
above the title (y 170-285, outside the safe zone: user-approved) and on both thumbnails, UNALTERED
(after the printed-ink finish, only scaled; same method as howbig). The page no longer draws a logo beside the counter.
A logo on a solid background (e.g. white mark on navy) keeps its background: only the empty margin is cropped.
LOGO MOTION (user, 17 Nov 2026): the logo moves up and fades out WITH the hook title when the chart starts moving, is gone
while the money bar shows, and comes back with the answer title at the end (renderer default; pixels still unaltered).
LOGO WORKFLOW (user, 17 Nov 2026): the USER supplies logos, usually after seeing the first version of an episode. If the
chosen company has no scripts/assets/logos/<company>.png, still make and schedule the episode without one, and say in the
final message "No <Company> logo on file: send it in this chat and I'll add it and swap the scheduled posts". When the user
sends a logo: save it UNALTERED (only scaled to 360 px wide; a logo on a solid background keeps it, crop only empty margin)
as scripts/assets/logos/<company-slug>.png and commit it; set "logo_key": "<company-slug>" in the data; re-render (the
renderer places it centred above the title, y 170-285, moving up and fading with the hook title and returning with the
answer title); QA it; host it under a new file name; edit the already-scheduled Buffer posts to the new video URL (same
captions, same time) with edit_post; update the log's file entry; send the user the new YouTube file and thumbnail.
Future episodes for that company pick the logo up automatically.
