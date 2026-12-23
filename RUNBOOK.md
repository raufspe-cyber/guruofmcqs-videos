# GURU OF MCQS daily English vocabulary video: runbook

Goal: every day at 20:20 (8:20 PM Asia/Karachi, changed 2026-12-23) publish ONE long English-vocabulary video (50 MCQs, Urdu voice,
3-second countdown, correct answer turns green and is read aloud) to the YouTube channel GURU OF MCQS.
Start date: 2026-12-21. If today (Asia/Karachi) is before 2026-12-21, do nothing and stop.

## Fixed facts
- Windsor YouTube account id for the channel GURU OF MCQS: **228233** (channel id UCM3BuVILFuAUD_G1RskJ5zQ).
  NEVER use account 223402 (that is a different channel, "rauf spe").
- Windsor free plan = 1 YouTube upload per day (resets 13:00 Karachi). Never try a 2nd upload in a day.
- Repo (public): https://github.com/raufspe-cyber/guruofmcqs-videos (push works). Public raw URL base:
  https://raw.githubusercontent.com/raufspe-cyber/guruofmcqs-videos/main/
- The user (Rauf) approved: public automatic publishing, English vocabulary, 50 MCQs a day, 8:20 PM.
- Source MCQs: https://guruofmcqs.com/english-vocabulary-set-N-mcqs/ (N=1..5), also english-vocabulary-mock-test,
  one-word-substitution, sentence-completion sections. Each MCQ is a `.q` DOM element (see "Extract").
- state.json in repo root = progress. `used_items` = words/phrases already used. NEVER repeat any.

## Step A: upload the queued video
1. `git clone --depth 1` the repo to /home/claude/guruofmcqs-videos (or pull). Read state.json.
2. Pick the lowest day in `queued_days` (folder queue/dayN with video.mp4, thumb.jpg, video.srt, meta.json).
3. Sanity check before publishing: video.mp4 duration 480-900 s (ffprobe) and size < 95 MB; meta.json present.
   If a check fails: do NOT upload, tell the user in the final message, stop.
4. Windsor `youtube_upload_video`: account "228233", video_url = raw URL of queue/dayN/video.mp4,
   title/description/tags from meta.json, made_for_kids false, privacy_status "public", category_id "27".
   (If the user later asks for private, use private.) Record the returned video id.
5. Thumbnail: Windsor `youtube_update_video_thumbnail` account 228233, image_url = raw URL of thumb.jpg.
   If refused, set it in YouTube Studio through Chrome (file_upload of thumb.jpg, <3.8 MB).
6. Subtitles (Urdu, with timing): YouTube Studio via Claude in Chrome: https://studio.youtube.com/video/<id>/edit
   -> Subtitles -> Add -> Upload file -> "With timing" -> upload queue/dayN/video.srt (clone path) -> Publish.
   Set language Urdu. If Chrome is unavailable, skip and report that subtitles are missing.
7. Update state.json: move N from queued_days to uploaded (store id + date), `git rm` queue/dayN/video.mp4
   (keep small files), commit, push.

## Step B: build the next video (day = state.next_day_to_build)
1. Prepare: `mkdir -p /home/claude/vwork && cp -r scripts/* /home/claude/vwork/ && cd /home/claude/vwork`
   (needs python3, Pillow with raqm, ffmpeg; pip install --break-system-packages pillow if missing).
2. Extract 50 NEW items with Claude in Chrome (open the set page, run JS). Output is cut at 1000 chars, so do chunks of ~12:
   ```js
   window.G=[...document.querySelectorAll('.q')].map(e=>e.querySelector('b').textContent.replace(/^\d+\.\s*/,'')
     .replace(/^Choose the word closest in meaning to .(.*?)\.?.$/,'S:$1').replace(/^Choose the word opposite in meaning to .(.*?)\.?.$/,'A:$1')
     +'|'+[...e.querySelectorAll('ol li')].map(l=>l.textContent).join('/')+'|'+e.querySelector('.ans b').textContent.replace('Answer: ','')); G.length
   ```
   then `G.slice(a,b).join('\n')`. Do not query outerHTML/cookies (blocked).
3. Allowed types only: synonym (S), antonym (A), phrasal verb "What does the phrasal verb X mean" (P).
   SKIP: spelling questions, analogies, anything whose answer cannot be understood by listening (also skip very long options).
   Also skip any word/phrase already in state.json used_items. Order: Set 1, Set 2, Set 3, Set 4, Set 5, then other sections.
   For one-word-substitution/sentence-completion MCQs there is no template yet: only use them if you add a clear template and keep
   questions short; otherwise stay with S/A/P.
4. Write items.txt, one line each: `T|word|optA/optB/optC/optD|L` (T = S, A or P; L = correct letter A-D). Exactly 50 lines.
   Mix is free; keep chapters of 10.
5. `python3 mkv.py items.txt` -> script.json and tts.json (Urdu question text with the English word, answer text).
6. TTS with Speko `audio_synthesize`, 10 calls (5 question batches, 5 answer batches), body exactly:
   `{"text": <10 items joined by "\n\n\n\n">, "voice":"ur-PK-AsadNeural","constraints":{"allowedProviders":{"tts":["azure"]}},"intent":{"language":"ur","region":"PK"}}`
   question batch b: items tts[i][0] for i in b*10..b*10+9; answer batch b: tts[i][1]. Tip: in bash,
   `python3 -c "import json;t=json.load(open('tts.json'));print(json.dumps('\n\n\n\n'.join(t[i][0] for i in range(0,10))))"`
   Each result says "saved to .../mcp-Speko-blob-<ID>.wav". Put the <ID> (e.g. 1797675964663-y9yxa5-58ec6283) of the 5 question
   batches, in order, into qblobs.txt (one per line) and of the 5 answer batches into ablobs.txt.
   The 5 calls of a kind are independent: send them in one message.
7. `mkdir -p aud ans && python3 vsplit.py` -> must end with `done` and NO `CHECK` lines
   (each question batch prints "sil 19 or 20", each answer batch "sil 9 or 10"). If a CHECK appears, re-generate that batch.
8. `python3 vrender.py` (about 90 s) -> video.mp4 + video.srt. Check `ffprobe` (1920x1080 h264+aac, 8-12 min) and look at one frame.
9. `python3 vthumb.py` -> thumb.jpg (edit the day label text if desired). `python3 meta.py video.srt <DAY> "Synonyms, Antonyms and Phrasal Verbs"` -> meta.json.
10. Copy video.mp4, video.srt, thumb.jpg, meta.json, items.txt into repo queue/day<DAY>/. Append the 50 words to state.json used_items,
    set next_day_to_build += 1, add DAY to queued_days. Commit and push (git config user.name/email first).
    Windsor fetches the video from GitHub raw, so it must be pushed before the next run's upload.

## Final message of every run
Say in a few lines: which video was uploaded (link), whether thumbnail and subtitles were set, which video is queued next,
and any problem. Also report Speko balance (credits_balance_get); warn the user if it is below $1.
Never publish anything that failed a check. Never touch other channels or videos.
