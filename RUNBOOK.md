# GURU OF MCQS daily video: runbook (CURRENT AFFAIRS, changed 2026-12-28 by Rauf)

Goal: publish ONE public video per scheduled slot to the YouTube channel GURU OF MCQS. **Schedule (Asia/Karachi, set by Rauf on 2027-01-02):
Mon-Thu 4-6 PM (task fires 17:00), Fri 3-5 PM (fires 16:00), Sat 10 AM-12 (NO run: Friday's upload uses the same Windsor quota day, see below), Sun 10:00.**
Windsor publishes immediately, so the upload happens at the start of the run; then build the next video.
**Topic: Pakistan + International CURRENT AFFAIRS (no more English vocabulary).**
**Alternate formats, one upload a day:** one day a LONG video (50 MCQs, ~14 min, 16:9), the next day a SHORT (4 MCQs, <60 s, vertical 9:16),
then long again, and so on. Day 8 = long, Day 9 = short, Day 10 = long, ... (see state.json `day_kinds`, `next_kind_to_build`).
Vocabulary videos Day 1-7 are finished and already uploaded. Never upload more than one video a day.

## Fixed facts
- Windsor YouTube account id for GURU OF MCQS: **228233** (channel UCM3BuVILFuAUD_G1RskJ5zQ). NEVER use account 223402.
- Windsor free plan = 1 YouTube upload per day (quota resets 13:00 Karachi). Never try a 2nd upload in a quota day.
- Repo (public): https://github.com/raufspe-cyber/guruofmcqs-videos. Raw base: https://raw.githubusercontent.com/raufspe-cyber/guruofmcqs-videos/main/
- Rauf approved: public automatic publishing, 8:20 PM, long + short alternating, current affairs (Pakistan + international) from various sources.
- state.json = progress: `uploaded`, `queued_days`, `day_kinds` ({"8":"long-ca","9":"short-ca"}), `next_day_to_build`, `next_kind_to_build`,
  `used_ca` (first 70 chars, lower-case, of every question already used: NEVER repeat), `used_items` (old vocabulary words).
- Tools: Windsor (youtube_upload_video, youtube_update_video_thumbnail), Claude in Chrome (extract MCQs, YouTube Studio subtitles),
  Speko audio_synthesize (Urdu voice ur-PK-AsadNeural), ffmpeg/Pillow (installed). The shell cannot reach guruofmcqs.com: read it through Chrome.

## Step A: upload the queued video (lowest day in `queued_days`)
1. Clone/pull the repo to /home/claude/guruofmcqs-videos, read state.json. If state shows an upload dated today (Karachi) OR any upload since the last 13:00 Karachi quota reset, do NOT upload (Fri 16:00 and Sat morning share one quota day).
2. Folder queue/dayN has video.mp4, video.srt, meta.json (+ thumb.jpg for long). Sanity check with ffprobe:
   long: duration 480-1000 s, 1920x1080; short: duration <= 61 s, 1080x1920; both: size < 95 MB, meta.json present. If a check fails: do NOT upload, tell Rauf.
3. Windsor `youtube_upload_video`: account "228233", video_url = raw URL of queue/dayN/video.mp4, title/description/tags from meta.json,
   made_for_kids false, privacy_status "public", category_id "27" (Education). Record the video id.
4. Long only: `youtube_update_video_thumbnail` account 228233, image_url = raw URL of queue/dayN/thumb.jpg (shorts need no thumbnail).
5. Subtitles (Urdu): Chrome -> https://studio.youtube.com/video/<id>/translations -> if it shows "Set language": open it, type Urdu, pick Urdu,
   Confirm -> "Upload manual" -> With timing -> Continue -> file_upload queue/dayN/video.srt into the hidden file input (use `find` "file input")
   -> then reload the page, click "Edit subtitles" and press **Publish** (top right). Toast "Urdu subtitles published" = done.
6. Update state.json: remove N from queued_days, append to uploaded {day, video_id, date, kind, thumbnail, subtitles}. `git rm queue/dayN/video.mp4`
   (keep small files), commit, push (git config user.name/email first).

## Step B: build the next video (day = next_day_to_build, kind = next_kind_to_build; then flip the kind)
Only build if fewer than 2 videos are queued. Work dir: `mkdir -p /home/claude/cwork && cp -r scripts/* /home/claude/cwork/ && cd /home/claude/cwork`.

### B1. Pick the questions (never repeat `used_ca`)
Primary source = Rauf's own site (current affairs with sources already noted per answer): pages
`/current-affairs-mcqs/`, `/national-current-affairs-daily-mcqs/`, `/international-current-affairs-daily-mcqs/`, `/current-affairs-daily-practice-mcqs/`,
`/current-affairs-mcqs-archive-*` (list them from the links on /current-affairs-mcqs/; new pages appear over time). In Chrome (open any guruofmcqs.com page), run:
```js
window.CA=[];for(const p of PATHS){const d=new DOMParser().parseFromString(await (await fetch(p)).text(),'text/html');
 for(const e of d.querySelectorAll('.q')){const b=e.querySelector('b'),o=[...e.querySelectorAll('ol li')].map(l=>l.textContent.trim()),a=e.querySelector('.ans');
  if(b&&o.length==4&&a)CA.push({src:p,q:b.textContent.replace(/^\d+\.\s*/,'').trim(),o,a:a.textContent.replace(/^.*?Answer:\s*/,'').trim()})}}
```
(avoid printing href values with "?": the tool blocks them; use `a.pathname`). Filter: question <= 150 chars (short: <= 110), each option <= 42 chars (short <= 30),
answer starts with "A." .. "D.", not in `used_ca`. Mix Pakistan first, then international. Long = 50 questions, short = 4 (one Pakistan-ish, one economy, one world, one sports/other).
If the site runs out of new questions: use WebSearch/WebFetch on Dawn, Express Tribune, The News, The Economist, Reuters etc. and write ORIGINAL factual MCQs
(question + 4 options + correct letter) from facts you have verified in at least one fetched article; do not copy article sentences. Never invent facts.
Transfer the chosen questions to the shell via `javascript_tool` in chunks (<1000 chars per output, several calls in parallel) as lines `question~optA~optB~optC~optD~L`
(file `items_ca.txt`, one line each, exactly 50 for long or 4 for short; Pakistan items first). Keep original typographic apostrophes.

### B2. Urdu spoken question
Write `urdu_ca.txt`: one line per question = short natural Urdu translation of the question (keep names/numbers recognisable, <= ~140 chars).
`python3 mkc.py items_ca.txt urdu_ca.txt` -> script.json + tts.json (question text "سوال نمبر N۔ ..." and answer text "درست جواب، آپشن X، <answer>").

### B3. Voice (Speko `audio_synthesize`), body exactly
`{"text": <items joined by "\n\n\n\n">, "voice":"ur-PK-AsadNeural","constraints":{"allowedProviders":{"tts":["azure"]}},"intent":{"language":"ur","region":"PK"}}`
- LONG: 10 calls (5 question batches of 10 = tts[i][0], 5 answer batches = tts[i][1]), all in one message. SHORT: 2 calls (4 questions, 4 answers).
- Print the texts with `python3 -c "import json;t=json.load(open('tts.json'));print(json.dumps('\n\n\n\n'.join(t[i][0] for i in range(0,10)),ensure_ascii=False))"`.
- The results are huge, so the tool saves them as files and the .wav files appear as `.../tool-results/mcp-Speko-blob-<ID>.wav` (path shown in the error text).
  `ln -sfn <that tool-results dir> /tmp/claude-tool-results/sess` (mkdir -p /tmp/claude-tool-results). The newest wav IDs sorted ascending are in call order:
  `ls .../mcp-Speko-blob-*.wav | sed 's/.*blob-//;s/\.wav//' | sort | tail -10 > allblobs.txt; head -5 allblobs.txt > qblobs.txt; tail -5 allblobs.txt > ablobs.txt`.
- LONG: `mkdir -p aud ans && python3 vsplit.py`: must end with `done`; question batches print "sil 19 or 20", answer batches "sil 9 or 10" (more than 10 min of audio total).
  "CHECK ans N ..." lines for very short answers (e.g. "33", "AfD") are false alarms; "CHECK aud" lines or wrong "sil" counts are real: re-generate that batch.
- SHORT: split the two blobs with vsplit's function:
  `python3 - <<E\nexec(open('vsplit.py').read().split("if __name__")[0])\nsplit("<QID>",1,4,'aud','q'); split("<AID>",1,4,'ans','a')\nE` (qid/aid = the 2 newest blob IDs).

### B4. Render
- LONG: `echo "Current Affairs  |  Pakistan & World" > label.txt; python3 vrender.py` (~90 s) -> video.mp4 + video_Urdu.srt (`cp video_Urdu.srt video.srt`).
  `python3 vthumb_ca.py "<Month Year>"` -> thumb.jpg; `python3 meta_ca.py video.srt <DAY> "<Month Year>"` -> meta.json. Check ffprobe (1920x1080 h264+aac, 8-16 min) and look at one frame + the thumbnail.
- SHORT: `python3 vshort.py` -> video.mp4 (1080x1920, must be < 60 s; THINK=2 in the script) + video_Urdu.srt; `cp video_Urdu.srt video.srt`.
  meta.json: copy queue/day9/meta.json as the template (title ends with "#Shorts", description has #Shorts). Look at one frame.

### B5. Queue it
Copy video.mp4, video.srt, meta.json, items_ca.txt, urdu_ca.txt, script.json (+ thumb.jpg for long) to queue/day<DAY>/. Update state.json: append the first 70 chars
(lower-case) of every question to `used_ca`, add DAY to `queued_days`, `day_kinds[DAY]="long-ca"|"short-ca"`, `next_day_to_build += 1`, flip `next_kind_to_build`. Commit and push
(Windsor fetches the video from GitHub raw, so it must be pushed before the next upload).

## Final message of every run
A few lines: which video was uploaded (link, long or short), thumbnail/subtitles status, which videos are queued next, any problem, and the Speko balance
(`credits_balance_get`; warn if below $1). Mention any facts you could not verify. Never publish anything that failed a check. Never touch other channels or videos.
