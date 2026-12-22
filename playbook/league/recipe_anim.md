> 22 Dec 2026 (user, feedback.md 12:38): NO automatic TikTok PHOTO posts any more - TikTok is posted automatically ONLY when the post is a VIDEO. For a still post make NO TikTok create_post; instead send the user the TikTok picture and the TikTok caption (copy-ready) so they upload it by hand with a recommended sound. Wins over 4k and every 'TikTok photo post (automatic)' line below.
> 11 Dec 2026 (user, feedback.md 19:40): NO TikTok copy any more - skip every TT_RIGHT / tt_flow.py / -tt step below; TikTok and Instagram both get the one full-width video.
# Recipe: ANIMATED Shorts (funnel, thennow, h2h, hundred) and STILL chart series (onevsrest, bycountry, worldshares, longview).
Used by any league slot. HOW to make them is unchanged from the old 5pm Daily Post. The series is GIVEN by the league plan
(howbig stays rested). Do not use anim_plan.py's can_post_today or its series/ranking limits; for the funnel still respect its
per-EPISODE "allowed" flags (`python3 /tmp/tev/scripts/anim_plan.py`).

0. SETUP: node with playwright is pre-installed (never reinstall), ffmpeg, Python with numpy, scipy, opencv-python, Pillow,
   fontTools, rsvg-convert; Inter font (`fc-list | grep -i inter`; install fonts-inter if empty). For a STILL series also
   `mkdir -p /mnt/user-data/outputs; cp /tmp/tev/scripts/*.py /tmp/tev/scripts/loops_index.json /tmp/; cp -r /tmp/tev/scripts/assets /tmp/assets`.
1. READ playbook/animated/animated.md (decision, cross-series and look rules, section 0), registry.json (episodes, title zones,
   render commands, outputs, thumbnail offsets, idea banks), the series' own rules file (funnel.md, thennow.md, h2h.md, hundred.md,
   or stills.md for the four still series) and its idea bank (<series>_bank.jsonl), the data library (playbook/animated/data/),
   events.json, h2h_rivalries.json, animated/log.jsonl, playbook/brand.md, playbook/feedback.md IN FULL (newest wins), and memory
   /areas/motion-graphic-shorts.md and /areas/money-flow-series.md.
2. TOPIC: follow the series' rules file's choosing section (add ideas, re-score the bank out of 100, same-episode penalty); funnel:
   best allowed episode and concrete topic today (animated.md section 2). It must reach the series' min_score, else next league
   candidate.
3. RESEARCH AND VERIFY exactly as the series' rules file says (every number: named primary source + a second source, with dates;
   thennow full yearly series saved to playbook/animated/data/<id>.json; h2h like for like, conversions in code; hundred groups
   from the same release adding to exactly 100; still series every year exactly as published, "rest" by subtraction, longview
   partial with 2-4 verified event markers). Re-verify any figure stored in a bank. Sample data in still_examples/ is never
   posted. Write the data file exactly as the renderer's docstring says (first 45 lines of scripts/<series>_short/<series>_short.py,
   or scripts/still_chart.py).
4. MAKE. ANIMATED: the series' `render` command from registry.json, OUTDIR /mnt/user-data/outputs, short slug; run in the
   background and wait (3-8 min). Never set TE_OUT_W or TE_SOLID for the main render; never edit a renderer, its look, timing or
   sound. Then the Facebook version: the same command again with env `TE_SOLID=1 TE_OUT_W=1080` into a separate OUTDIR, then
   `python3 /tmp/tev/scripts/fb_copy.py <that SLUG-auto.mp4> <final name>-fb.mp4`. STILL: stills.md sections 2-3:
   `cd /tmp && python3 -I still_chart.py data.json /mnt/user-data/outputs/<slug>.svg`, LOOK at a PNG; music from /tmp/loops_index.json
   (mcp__Google_Drive__download_file_content, one call at a time) with `python3 /tmp/loop_music.py /tmp/track.mp3 /tmp/loop.wav /tmp/loop.json --min 6 --max 10`;
   `SEED=<YYYYMMDD mod 1000> LOOP_LEN=<length_s> AUDIO=/tmp/loop.wav nohup python3 -I video_card.py /mnt/user-data/outputs/<slug>.svg /tmp/<slug>-raw.mp4 graph > /tmp/vid.log 2>&1 &`,
   poll for "done", then `ffmpeg -y -i /tmp/<slug>-raw.mp4 -c:v libx264 -preset slow -crf 10 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a copy -movflags +faststart /mnt/user-data/outputs/<slug>-4k-loop.mp4`,
   a first-frame <slug>-thumb.png, `fb_solid.py` for the -fb.mp4 and `feed_image.py` for the PNG pictures (feedback.md) [Facebook picture: `FEED_EQ=20-100` in front, random equal border, feedback.md 5 Dec; Instagram without it].
4a. SERIES FONT (user 5 Dec 2026, feedback.md "EACH SERIES GETS ITS OWN TITLE FONT"): STILL series: before MAKE run
   `python3 /tmp/tev/scripts/look_check.py env <series>` and prefix the still_chart.py command with EVERY env line it prints (TE_TITLE_FONT and TE_TEXT_FONT_DIR, feedback.md 6 Dec 13:30). Every
   series, after SCHEDULE: if `look_check.py status <series>` says PENDING, make the font sheet, send it with the checklist message,
   commit looks.json (animated HTML series: the choice is recorded, not applied yet).
4a2. LOOK (STILL series only; user 5 Dec 2026, feedback.md "A NEW LOOK FOR EVERY POST + SIX OTHER OPTIONS"): after still_chart.py, design FOUR looks (P + A-C; 6 Dec),
   run look_options.py make ... --spec --pick-first (no --moving), apply P, carry the printed env into the video commands. Any failure -> normal look.
   After SCHEDULE send the options sheet and the reply-with-a-letter message.
4a3. (STILL series; user 5 Dec 2026, feedback.md "FACEBOOK MOTION COPY PER CHART, 10 SECOND MINIMUM ..."): still videos >= 10 s; the Facebook picture is built
   from the `look_options.py fblogo` SVG; bar / axis rebuilds may be merged into the options sheet.
4a4. FACEBOOK SPLIT (user 5 Dec 2026, feedback.md "CHART-ONLY FEED PREVIEW FOR ALL ANIMATED SERIES"): after the -fb.mp4 exists, run fb_split.py --auto
   (card SVG for still series, `auto` for the HTML series); exit 0 -> post the -fb-split.mp4 on Facebook; exit 7 or 4 -> the normal -fb.mp4.
4b. TIKTOK COPY (user rule 4 Dec 2026, feedback.md "TIKTOK COPY FOR EVERY SERIES"). STILL series: the video_card.py command once
   more with `TT_RIGHT=840` in front (output /tmp/<slug>-tt-raw.mp4), re-encode like the main video to <slug>-tt.mp4; "no TikTok copy
   needed" (exit 7) or "STOP" (exit 8) -> TikTok gets the main video. ANIMATED: hundred and thennow only (their numbers run into
   TikTok's button column): the series' `render` command once more with env `TT_RIGHT=840` into a separate OUTDIR; its SLUG-auto.mp4
   is the TikTok copy. funnel and h2h already keep clear of the buttons: no copy, TikTok gets the main video. In every case
   color_tag the copy, LOOK at two frames (nothing cut off, nothing overlapping the title, the chart and its numbers end well left
   of the right edge), host it as <final name>-tt.mp4 and use it ONLY in the TikTok create_post (same thumbnailOffset). If a frame
   looks wrong, TikTok gets the main video and the final message says so. Log "tt_file".
5. QA (mandatory): every final mp4 h264 30 fps, AAC audio, bt709/tv label (`python3 /tmp/tev/scripts/color_tag.py <file>`). ANIMATED:
   1440x2560 (Facebook copy 1080x1920), 25-45 s (hundred 15-30 s); LOOK at every QA contact sheet in the series' outputs, both
   thumbnails and 2-3 more frames: title in its zone on 2 lines, every number matches the data and build file, labels readable,
   gold answer at the end and hidden on the cover frame, nothing outside the safe zones, look as feedback.md says for moving
   videos. STILL: 2160x3840, 10-12 s; LOOK at two frames and the pictures: headline, subtitle, chart, footer, source and logo
   present, numbers match data.json, totals right, labels not colliding. Two repair attempts; if still failing do not post: tell
   the user with the files attached, log it, stop.
6. HOST: videos/anim_<series>_<episode>-<slug>-<YYYY-MM-DD>.mp4 (final file = <slug>-auto.mp4 animated, <slug>-4k-loop.mp4 still; this
   "anim_" name is how the analytics identify the series) plus -fb.mp4 and, for stills, -ig.png / -fb.png; newest 14 per prefix;
   commit, pull --rebase, push; raw URLs must answer 200/206 (ranged curl, retry 5 times). Hosting failed -> do not post.
7. SCHEDULE per league.md section 2, with thumbnailOffset in the video metadata (funnel 33; thennow, h2h, hundred = thumb_ms from
   SLUG-build.json; still 0). ANIMATED captions never give away the answer in the first line (thennow: hook on the past value;
   h2h: on the matchup, never the winner; hundred: on the question). Facebook caption lists the figures, periods and sources.
   [5 Dec 2026, feedback.md "WHICH VIDEO TO SEND THE USER": step 8 is REPLACED - send the FACEBOOK version when the post is animated, the TIKTOK version when it
   is a still; no YouTube file, thumbnail or YouTube title message any more.]
8. YOUTUBE FOR THE USER: SendUserFile (status proactive) animated = <slug>-youtube.mp4 + <slug>-thumb-tease.png; still =
   <slug>-4k-loop.mp4 + <slug>-thumb.png; then SendUserMessage a YouTube title (under 70 characters, ending #Shorts), 2-sentence
   description, 3 hashtags and the thumbnail file name.
9. LOG: playbook/animated/log.jsonl {"date","style","episode","topic","repeat_key","score","status":"scheduled","reason","due","file",
   "channels","post_ids","sources":[...],"slot","league"} (still: + "track","loop_s"); mark the bank idea "used" with used_on and
   save the bank, data-library, events and rivalry additions; league log (league.md 3). Memory: append
   "- <date>: <league> - <series>/<episode> - <topic>, <time> UK" to /areas/motion-graphic-shorts.md; funnel earnings also
   "Charted (funnel Short): <Company>, <quarter>, made <date>" to /areas/money-flow-series.md.

4g. (user 6 Dec 2026, feedback.md "THREE LOOK OPTIONS, SIX NO-RULES STYLE EXPERIMENTS, FACEBOOK PICTURE-OR-REEL DICE"): options sheet A-C;
   six style experiments U-Z of the series' chart_type from a fresh chart-type search (style_log.jsonl, no repeats); animated series roll
   fb_dice.py for the Facebook picture-or-reel choice. That entry wins over older steps here.
4y. FUNNEL PICTURES (user 9 Dec 2026, feedback.md 2026-12-09 18:30): the funnel series' Facebook and Instagram pictures come from `scripts/funnel_picture.py <data.json> <final name>` (wide funnel redraw), not from fb_dice.py still.
4h. (user 6 Dec 2026 00:32, feedback.md "TIKTOK = MOTION ONLY, 6-10 SECONDS"): Facebook and Instagram = pictures; TikTok only when the video moves, 6-10 s
   (long animated series keep their length); send the user only the TikTok video, never YouTube. Wins over 4e and the 10 s minimum.
4i. (user 6 Dec 2026 02:31, feedback.md "TIKTOK FLOW VIDEOS PICK ANIMATION + BACKGROUND AT RANDOM"): flow cards' TikTok video from tt_flow.py
   (random flow/build animation, white-to-cream or paper background); NO A-C options sheet; NINE style experiments R-Z. Wins over 4d/4g.
4j. (user 6 Dec 2026 23:35): R-Z and J-M drafts use the approved style kits (kits.json, kit_pick.py) - see recipe_card.md 4j and feedback.md.
4k. (user 7 Dec 2026 00:48, feedback.md "STILL POSTS GO TO TIKTOK TOO"): a post with no motion also goes to TikTok as a photo post using the exact Facebook picture (automatic); the final message lists those TikTok posts so the user can add a sound. Wins over 4h's "still: no TikTok".

4z. FINISH DICE (user 8 Dec 2026, feedback.md "FINISH DICE"): for a STILL post, after the flat Facebook picture is finished run `finish_pick.py <series> --log playbook/league/finish_log.jsonl`; on "paper" run the printed soft_paper.py command on the Facebook picture (and on the Instagram picture) before hosting. Not for moving videos. Log and report the finish.
