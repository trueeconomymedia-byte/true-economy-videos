> 22 Dec 2026 (user, feedback.md 12:38): NO automatic TikTok PHOTO posts any more - TikTok is posted automatically ONLY when the post is a VIDEO. For a still post make NO TikTok create_post; instead send the user the TikTok picture and the TikTok caption (copy-ready) so they upload it by hand with a recommended sound. Wins over 4k and every 'TikTok photo post (automatic)' line below.
> 11 Dec 2026 (user, feedback.md 19:40): NO TikTok copy any more - skip every TT_RIGHT / tt_flow.py / -tt step below; TikTok and Instagram both get the one full-width video.
# Recipe: CARD series (the 14 series in playbook/series.json). Used by any league slot. HOW to make it is unchanged from the old Daily Post.
The series is GIVEN by the league plan (do not use the rotation, fallbacks or daily_plan.py). Slug = short-topic-words.

0. SETUP `mkdir -p /mnt/user-data/outputs; cp /tmp/tev/scripts/*.py /tmp/tev/scripts/loops_index.json /tmp/; cp -r /tmp/tev/scripts/assets /tmp/assets`.
   Needs Python with fontTools, numpy, scipy, Pillow, opencv-python, rsvg-convert, ffmpeg (pip install --break-system-packages what is
   missing). Never change template geometry, renderers or te_lib.py.
1. READ playbook/brand.md (template, "Clarity first", caption limits), playbook/feedback.md IN FULL (the user's rules: newest entry
   wins over older ones and over this recipe: card look, fonts, palette, logo, headline, solid/paper background, pictures, Facebook
   version, quality), the series' entry in series.json (topics, forms, sources, verification rules, and `rules`: how_company only
   with a genuinely newer reported quarter, trend only if truly trending and verifiable, us_vs_uk layout) and playbook/log.jsonl.
   Memory: mcp__memory__memory_read /areas/true-economy-series.md and /areas/money-flow-series.md.
2. TOPIC: the most interesting/current unused topic of the series (or a clearly stronger one in the same spirit).
3. RESEARCH AND VERIFY: every number has a named source and date; same year/definition across compared items; key numbers
   cross-checked on a second source; derived numbers computed in code; write /tmp/post.json with numbers and source URLs. If
   WebFetch fails for a site retry once, then another primary source (IMF, World Bank, OECD, SEC filing) and WebSearch extended.
   If it cannot be verified from two sources: next league candidate.
4. BUILD: how_company -> `python3 -I /tmp/make_flow.py data.json` (tested pipeline, keys in its docstring). Every other series ->
   write /tmp/make_post.py with `from te_lib import *` (read its docstring) and build a NEW design for the topic in the current
   card look from feedback.md; ONE big idea, clarity first, wave series with Card.alluvial; register animation only for the focal
   point (Card.ribbon / Card.pulse). Save /mnt/user-data/outputs/<slug>.svg, render a PNG and LOOK at it (nothing clipped,
   overlapping or colliding; numbers match post.json); fix until clean. Also export <slug>.png, <slug>-4x.png, <slug>.pdf.
4c. SERIES FONT (user 5 Dec 2026, feedback.md "EACH SERIES GETS ITS OWN TITLE FONT"): before step 4 run `python3 /tmp/tev/scripts/look_check.py env <series>` and
   prefix every build command with EVERY env line it prints (TE_TITLE_FONT and TE_TEXT_FONT_DIR: the whole card in the series font, feedback.md 6 Dec 13:30; nothing printed = build as before). After step 10, if
   `look_check.py status <series>` says PENDING: make the font sheet, send it with the checklist message, commit looks.json.
4d. LOOK (user 5 Dec 2026, feedback.md "A NEW LOOK FOR EVERY POST + SIX OTHER OPTIONS"): after the card SVG passes its check, design FOUR looks (P + A-C; 6 Dec) for this chart,
   run look_options.py make ... --spec --pick-first, apply P, and carry the printed env into every video command. Any failure -> normal look, say so.
   After step 10 send the options sheet and the reply-with-a-letter message.
4e. (user 5 Dec 2026, feedback.md "FACEBOOK MOTION COPY PER CHART, 10 SECOND MINIMUM ..."): every card video >= 10 s (longer loop from the same track, never a loop played
   twice); flow cards get their Facebook reel from fb_motion.py with a move chosen for the chart; still cards get the Facebook picture from the fblogo SVG;
   charts with bars or an axis get one or two rebuilt versions merged into the options sheet.
4f. FACEBOOK FLOW COPY (user approved 5 Dec 2026, feedback.md "SECTIONS BUILD IN"): flow cards get their -fb reel from fb_build.py (sections grow in, no zoom), not fb_solid.py.
5. MUSIC: /tmp/loops_index.json (usable true), choose by mood among the top 3, never the previous post's track; download with
   mcp__Google_Drive__download_file_content (fileId = driveId; one call at a time; if the saved file is not already an mp3:
   `python3 /tmp/b64_extract.py <saved_file> /tmp/track.mp3`); `python3 /tmp/loop_music.py /tmp/track.mp3 /tmp/loop.wav /tmp/loop.json --at <start_s>,<length_s>`;
   LOOP_LEN = length_s. Three failures -> silent video, LOOP_LEN=8, say so (TikTok 6-10 s, feedback.md 6 Dec 00:32).
6. VIDEO: `cd /tmp && SEED=<YYYYMMDD mod 1000> LOOP_LEN=<length_s> AUDIO=/tmp/loop.wav nohup python3 -I video_card.py /mnt/user-data/outputs/<slug>.svg /tmp/<slug>-raw.mp4 graph > /tmp/vid.log 2>&1 &`
   (video_card_seq.py for a station-path card); poll until /tmp/vid.log has a line starting "done". Then
   `ffmpeg -y -i /tmp/<slug>-raw.mp4 -c:v libx264 -preset slow -crf 10 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a copy -movflags +faststart /mnt/user-data/outputs/<slug>-4k-loop.mp4`
   and `python3 /tmp/tev/scripts/color_tag.py` on it. Never set OUT_H or TE_SOLID for the main video.
7. FACEBOOK + PICTURES (feedback.md entries of 30 Nov - 4 Dec): `python3 /tmp/tev/scripts/fb_solid.py <slug>.svg <name>-fb.mp4`
   (same LOOP_LEN/AUDIO/SEED env); then `python3 /tmp/tev/scripts/feed_image.py` as feedback.md describes [Facebook picture: `FEED_EQ=20-100 FEED_LONG=2048` in front (random equal border, 2048 px long side: feedback.md 5 Dec + 8 Dec 09:45); Instagram without them, 1080 wide; TikTok photo = the Instagram file]: STILL card -> Instagram and
   Facebook get PNG pictures (<name>-ig.png, <name>-fb.png; from the -feed.svg when the card look writes one), MOVING card -> reels
   (Facebook gets the -fb.mp4).
7b. TIKTOK COPY (user rule 4 Dec 2026, feedback.md "TIKTOK COPY FOR EVERY SERIES"): run the video step once more with
   `TT_RIGHT=840` added in front (same SEED / LOOP_LEN / AUDIO, output /tmp/<slug>-tt-raw.mp4). It prints "tt: focal part scaled to
   N%" and "done" -> re-encode exactly like the main video to <slug>-tt.mp4, color_tag it, LOOK at one frame (nothing cut, nothing
   on the headline or footer, chart ends well left of the right edge) and host it as <name>-tt.mp4: TikTok gets THIS file. If it
   prints "no TikTok copy needed" (exit 7) the main video already clears TikTok's buttons: TikTok gets the main video. If it prints
   "STOP" (exit 8) or the frame looks wrong: TikTok gets the main video and the final message says so. A card script that has its
   own narrower layout (env RIGHT, e.g. make_post_wave_duo.py) may use `RIGHT=840` instead. Instagram, Facebook and YouTube never
   use the -tt file. Log "tt_file".
8. QA (mandatory): ffprobe (2160x3840 h264, bt709/tv label, duration = loop, audio not silent, peak below 0 dB); LOOK at four
   frames of the final video and at every picture: everything present, spelled right, matching post.json, in the current look
   from feedback.md, nothing clipped or colliding, a first-time viewer can say what it shows in one sentence. Two repair attempts;
   if still failing do not post: tell the user with the files attached, log it, stop.
9. HOST: `cd /tmp/tev && cp` the files to videos/<series>-<slug>-<YYYY-MM-DD>.mp4 (+ -fb.mp4, -ig.png, -fb.png); the name MUST start
   with the series id (the analytics read it); keep the newest 14 per series prefix (git rm older); commit, pull --rebase, push;
   each raw URL https://raw.githubusercontent.com/trueeconomymedia-byte/true-economy-videos/main/videos/<file> must answer 200/206 to
   `curl -s -o /dev/null -w '%{http_code}' -r 0-100 <url>` (retry 5 times, 20 s apart). Hosting failed -> do not post, tell the user.
   [5 Dec 2026, feedback.md "WHICH VIDEO TO SEND THE USER": in step 10 send the FACEBOOK version when the post moves, the TIKTOK version when it is a still;
   no YouTube file, thumbnail or YouTube title message any more.]
10. SCHEDULE per league.md section 2. Then SendUserFile (status proactive): the main mp4 (display render) + a thumbnail PNG of
   its first frame, and SendUserMessage a ready-to-paste YouTube title (under 70 characters, ending #Shorts), 2-sentence
   description and 3 hashtags.
11. LOG: playbook/log.jsonl {"date","series","topic","form","bg","track","loop_s","channels","sources":[...],"slot","league",
   "ig_image","fb_image","fb_file","company_quarter" (how_company)} + league log (league.md 3). Memory: append
   "- <date>: <league> - <series> - <topic>, track: <title>" to /areas/true-economy-series.md (read first for the version);
   how_company also "Charted: <Company>, <quarter>, made <date>" to /areas/money-flow-series.md.

4g. (user 6 Dec 2026, feedback.md "THREE LOOK OPTIONS, SIX NO-RULES STYLE EXPERIMENTS, FACEBOOK PICTURE-OR-REEL DICE"): options sheet A-C;
   six style experiments U-Z of the series' chart_type from a fresh chart-type search (style_log.jsonl, no repeats); animated series roll
   fb_dice.py for the Facebook picture-or-reel choice. That entry wins over older steps here.
4h. (user 6 Dec 2026 00:32, feedback.md "TIKTOK = MOTION ONLY, 6-10 SECONDS"): Facebook and Instagram = pictures; TikTok only when the video moves, 6-10 s
   (long animated series keep their length); send the user only the TikTok video, never YouTube. Wins over 4e and the 10 s minimum.
4i. (user 6 Dec 2026 02:31, feedback.md "TIKTOK FLOW VIDEOS PICK ANIMATION + BACKGROUND AT RANDOM"): flow cards' TikTok video from tt_flow.py
   (coin flip: plain flow loop or the smooth build of tt_build.py - cover, first column moving, then stage by stage; white-to-cream or paper background; feedback.md 6 Dec 13:10); NO A-C options sheet; NINE style experiments R-Z. Wins over 4d/4g.
4j. (user 6 Dec 2026 23:35, feedback.md "STYLE KITS ARE LIVE FOR THE NO-RULES DRAFTS"): every R-Z and J-M draft is built in one approved kit from playbook/league/kits.json, picked with scripts/kit_pick.py; A-F look options and the default post are unchanged.
4k. (user 7 Dec 2026 00:48, feedback.md "STILL POSTS GO TO TIKTOK TOO"): a post with no motion also goes to TikTok as a photo post using the exact Facebook picture (automatic); the final message lists those TikTok posts so the user can add a sound. Wins over 4h's "still: no TikTok".

4z. FINISH DICE (user 8 Dec 2026, feedback.md "FINISH DICE"): for a STILL post, after the flat Facebook picture is finished run `finish_pick.py <series> --log playbook/league/finish_log.jsonl`; on "paper" run the printed soft_paper.py command on the Facebook picture (and on the Instagram picture) before hosting. Not for moving videos. Log and report the finish.
