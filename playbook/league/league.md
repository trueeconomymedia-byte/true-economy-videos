# True Economy LEAGUE (user design, approved 4 Dec 2026). This file is the master rule for the three daily slot tasks.

Three slots, one pyramid. Every series (cards, still charts, animated Shorts) lives in ONE pool; its league decides its slot.
| League | slot id | Posts at (UK) | Series |
|---|---|---|---|
| Premier League | premier | 19:30 | 7 best (opened up from 5 on 6 Dec 2026) |
| Championship | championship | 17:00 | 10, proven and new series mixed (6 Dec 2026 23:50) |
| League One | league_one | 12:30 | everything else |
The table (playbook/league/league.json, table.md) is refreshed every morning by the "League Table" task (scripts/league.py table):
promotion/relegation is automatic (rules in the script docstring). Never edit league.json by hand. Markets Daily and Stock Market
Today are BINNED (4 Dec 2026): never post them. The old per-schedule choosing (series.json rotation, daily_plan.py, anim_plan.py
series slots, brain ranking.json slots) is REPLACED by this file; everything about HOW a post is made and looks is unchanged.

## 1. Choose (every slot task)
1. `python3 /tmp/tev/scripts/league.py plan <slot>` -> `candidates`, best first. If league.json's "updated" is not today, first run
   `python3 /tmp/tev/scripts/league.py table` (uses the data already in the repo) and commit it.
2. Work down the candidates with "allowed": true. (Need a whole data FILE, e.g. a monthly series? Request it through GitHub: feedback.md 2026-12-07 22:20.) For each: pick its best topic/episode today, research and verify it, and make
   it with the recipe for its kind: kind "card" -> playbook/league/recipe_card.md; kind "animated" or "still" ->
   playbook/league/recipe_anim.md. First one whose numbers fully verify is today's post. Same verification standard for every
   fallback (named primary source + a second source); never loosen it; never publish an unverified number.
3. Variety rules (on top of league.py's): no topic repeated within 56 days in a series (playbook/log.jsonl, animated/log.jsonl,
   league/log.jsonl); no SUBJECT (e.g. housing, oil, tax, a given company) already used by ANY slot in the last 7 days or
   scheduled today; vary the chart shape from the last two posts of this slot.
4. If no allowed candidate can be verified, use not-allowed ones only for reason "2 posts in the last 7 days"; if still nothing,
   post nothing, log status "skipped" with reasons, and tell the user in one short message.

## 2. Schedule in Buffer (ALWAYS a scheduled post, never the queue; user 4 Dec 2026)
- mode "customScheduled", schedulingType "automatic", dueAt = today at the slot's time, Europe/London, ISO 8601 with the right
  offset (GMT +00:00, BST +01:00). The same dueAt on every channel. Never addToQueue, never shareNow.
- LATE RUN: if the slot time is less than 20 minutes away or already past (e.g. the user fired the task by hand), use dueAt = now
  + 20 minutes instead, unless that lands within 75 minutes of another league slot time or after 22:00 UK: then post nothing.
- TIKTOK = VIDEO POSTS ONLY (user 22 Dec 2026 12:38): a STILL post is NOT sent to TikTok through Buffer. The run sends the user the
  TikTok picture (SendUserFile) and, in the final message, the TikTok caption in one copy-ready block (title hook line, caption, hashtags),
  labelled "TikTok - upload by hand"; log "tiktok": "manual". Video posts go to TikTok automatically as before.
- Channels: the connected TikTok, Instagram and Facebook channels (list_channels, live; minus any platform
  playbook/brain/routing.json excludes for the series). Never YouTube: the user posts only long-form clips there. Send the user the Facebook version (moving post) or the TikTok version (still post) instead - feedback.md 5 Dec 13:55.
- INSTAGRAM REELS (user 10 Dec 2026 20:25): a post WITH MOVEMENT (motion check exit 2) goes to Instagram as a REEL - the FULL-WIDTH
  video rendered from the -feed.svg, and TikTok gets THE SAME full-width video (no TikTok right-hand spacing, no -tt copy: user 11 Dec 19:40), metadata.instagram {"type":"reel","shouldShareToFeed":true}. Still posts: Instagram picture as before. Facebook: pictures
  only, unchanged. Send the user the TikTok and Instagram videos plus the Facebook picture. feedback.md 10 Dec 20:25 + 11 Dec 19:00.
- What each platform gets, captions, picture-vs-reel, PNG pictures, the Facebook solid version and video quality: exactly as
  playbook/feedback.md (newest entries win) and playbook/brand.md say, and as the recipe says. Instagram at most 5 hashtags, no
  firstComment; Facebook news-article caption 900-1,300 characters with a title (reel title in the video metadata; picture
  posts have none), at most 2 hashtags; TikTok title hook under 90 characters. British spelling, no financial advice.
- FINISH: NO PAPER (user 8 Dec 2026 22:29: drop the paper background, "I don't want any more"). Every STILL picture is posted FLAT - no card texture,
  no printed ink, no soft_paper / paperize / FB_PAPER. finish_pick.py now always says flat. feedback.md 8 Dec 22:30.
- Confirm every post with get_post (status scheduled, right time). Retry a failed create_post once, then continue.

## 2b. Drafts sent with EVERY post (REQUIRED; user 7 Dec 2026: "isn't there meant to also be no rules options too?")
Every post that has a card or chart gets THREE sheets, not one. A run that sends only the A-F looks is NOT finished.
1. A-F FACEBOOK LOOKS (look_options.py, as feedback.md 14:41 / 14:58 / 15:09 say).
2. R-Z NINE NO-RULES STYLE EXPERIMENTS (feedback.md 02:31, 12:25, 12:45, 12:49): new ways to draw THIS chart's data, researched from
   inspiration_sources.json first (WebFetch the 2-3 best pages), Facebook shapes 1.91:1 to 4:5, real logo bottom/top right, no all-caps.
3. J-M FOUR REMIXES OF TODAY'S POST (feedback.md 12:40): same information as the default post, 1080x1350, Instagram-focused sources first.
- FONTS SETUP (8 Dec 2026): mkdir -p ~/.fonts/headline && cp /tmp/tev/scripts/assets/fonts/headline/*.ttf ~/.fonts/headline/ && fc-cache -f
  (headline font rotation, te_headline.py; feedback.md 8 Dec 15:10).
- HEADLINE BAR (user 16 Dec 2026, feedback.md 16 Dec 01:27): eight approved shapes, `python3 /tmp/tev/scripts/te_headbar.py pick <series> <1|2>`; one-line headline = dash on top (thick or thin), two-line = dash on top or vertical bar left (thick or thin, 34 or 44 px gap). Rotate them across A-F, R-Z and J-M; series with a saved no-bar default keep it on the main post.
- PALETTE (user 16 Dec 2026, feedback.md 16 Dec 00:55): A-F, R-Z and J-M drafts use ONLY the True Economy palette for data colours (`python3 /tmp/tev/scripts/te_palette.py list`); R-Z and J-M headlines use an approved headline font. kit_pick.py already returns kits moved onto these rules. Backgrounds, headers, footers and their fonts are unchanged. Run `te_palette.py check` on every draft SVG before the sheet goes out.
- LOOK: every R-Z and J-M draft is built in ONE approved style kit: `python3 /tmp/tev/scripts/kit_pick.py <chart type> 13 --log <series>`,
  first 9 kits -> R-Z, next 4 -> J-M (feedback.md 23:35). Kit fonts: `mkdir -p ~/.fonts/kits && cp /tmp/tev/scripts/assets/fonts/kits/*.ttf ~/.fonts/kits/ && fc-cache -f`.
- Sheets: `free_sheet.py` (R-Z) and `free_sheet.py ... --letters JKLM --heading "REMIXES OF TODAY'S POST, NO HOUSE RULES"`, both with
  --log playbook/league/style_log.jsonl --series <id>; caption each draft with its idea + "kit: <kit name>". Exact verified numbers,
  honest scales, source line, caps_check.py on every SVG, LOOK at every draft before the sheet goes out.
- ORDER: schedule the post in Buffer FIRST (the post must never wait for drafts), then build and send the drafts. Budget: keep each
  draft simple and correct rather than elaborate; a smaller sheet (at least 5 R-Z and 2 J-M) is allowed only if time runs short, and the
  final message must then say how many were made and why.
- LAYOUT VARIATIONS (user 7 + 9 Dec 2026). The built variations are:
  1 "chart first" (one-line headline + subheading + source at the bottom, logo in the emptier top corner, wide border);
  2 "full-width headline" (one line across the top), left or centred;
  3 HEADLINE BAND: `scripts/header_band.py CHART.png OUT.png --title ... --theme dark|light --pos top|bottom --corners round|square`
    (dark = black band + white headline, light = white band + black headline; headline only in the band, the subheading AND logo stay on
    the chart; headline font Libre Franklin);
  4 ARTICLE CARD (dark): `scripts/article_card.py CHART.png OUT.png --kicker ... --title ... --stand ... --theme dark` (chart on black,
    red kicker, serif headline, italic standfirst; font sets A Newsreader / B Instrument Serif / C Playfair Display);
  5 LIGHT ARTICLE CARD: same script `--theme light --pos top|bottom` (text section white if the chart is cream, cream if it is white;
    fonts A or C only).
  In 3-5 the chart is drawn at its series' own designed size (never forced square) and, for 4-5, with logo_pos "none": the logo lives in
  the text section (TE + 5 px separator in the corner, article_card.py default). Instagram gets the 4:5 refit when a card comes out shorter.
  A-F (user 9 Dec 12:37 "show more variations"): AT LEAST THREE of the six options are built variations 1-5, and rotate so a run never
  repeats yesterday's set (vary dark/light, top/bottom, corners); use the band/article looks whenever the chart is square, landscape or
  needs explaining. R-Z / J-M: use them ONLY when they work for that chart (clean, nothing cramped); never forced.
  HEADLINE FONTS (user 9 Dec 12:37, set changed 12:56): every headline in A-F and in the variations uses an APPROVED font only: the
  series' approved font if it has one (looks.json), else one of the FIVE approved headline fonts picked at random (te_headline.py):
  Times-style, DM Serif Display, Gloock, Frank Ruhl Libre, Libre Caslon Text. EXCEPT the headline band (header/footer band), which keeps
  Libre Franklin (clear writing), while the article cards (dark and light) also pick their HEADLINE from these five at random (user 9 Dec 12:59; their italic standfirst keeps its set's font). No other headline fonts (replaces the
  6 Dec 14:58 "contrasting families" idea for headlines). Font reference sheet: `look_check.py fontsheet` (approved fonts only).
  Rules: feedback.md 7 Dec 20:30 to 21:40, 9 Dec 00:00 to 12:37.
- FOOTER (user 8 Dec 2026): every A-F look and every R-Z / J-M draft ends with ONE of the four fixed footers (scripts/te_footer.py:
  rule_above, divider, logo_underline, logo_underline_bleed) with a one-line source and the TE lockup logo. feedback.md 8 Dec 15:00.
- SEND all three sheets with SendUserFile before the final message.

## 3. Log
- The recipe's own log line (playbook/log.jsonl for cards, playbook/animated/log.jsonl for animated/still) exactly as before,
  plus "slot" and "league".
- ONE line in playbook/league/log.jsonl: {"date","slot","league","series","kind","topic","subject","status":"scheduled"|"skipped",
  "due","post_ids","file","replaced" (series tried first and why they failed, if any)}.
- Commit and push (git pull --rebase origin main first; retry a failed push 3 times, 15 s apart).

## 4. Final message (SendUserMessage, short, phone-friendly)
BEFORE it, SEND the scheduled pictures with SendUserFile (user 9 Dec 2026: "can we also see the Instagram render as well as the Facebook"):
the Facebook picture AND the Instagram picture (the same file goes to TikTok as a photo post) [22 Dec 2026 12:38: NOT posted to TikTok automatically any more - the user gets the picture + TikTok caption to upload by hand; league.md 'TIKTOK = VIDEO POSTS ONLY'], named e.g. "<topic> Facebook.png" and
"<topic> Instagram.png"; for a video post send the TikTok video plus the Facebook picture as before. Say "Facebook and Instagram pictures sent".
League and slot time, series and topic with the headline number, the series' place in its league table, "QA passed", channels
scheduled and the time (and failures), which series was first choice if it was replaced and why, then the three sheet lines:
"Six Facebook looks: reply A-F", "Nine style experiments: reply R-Z", "Four remixes: reply J-M" (each before <slot time>), any TikTok
photo posts that need a sound, then "Sources:". [22 Dec 2026 12:38: NOT posted to TikTok automatically any more - the user gets the picture + TikTok caption to upload by hand; league.md 'TIKTOK = VIDEO POSTS ONLY'] If a sheet is missing or short, say so and why: never leave it out silently.
