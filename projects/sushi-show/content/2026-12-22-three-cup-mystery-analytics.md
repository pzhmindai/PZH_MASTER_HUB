# Sushi Show — Analytics Check & Short Draft
Date: 2026-12-22
Status: DRAFT / READ-ONLY ANALYTICS
Source: Existing Windsor.ai connections only. No account settings or content were changed.

## 1. Live analytics snapshot

### YouTube
- Connected channel identity returned by Windsor.ai: **SUSHI SHOW**.
- Window requested: last 28 days (2026-11-24 through 2026-12-22); the connector returned daily rows through 2026-12-19.
- Daily rows returned: 26.
- Views across returned daily rows: **27**.
- Estimated minutes watched across returned rows: **2**.
- Subscribers gained/lost attributed to video rows: **0 / 0**.
- Average view duration and average view percentage were mostly null; do not infer retention from missing values.
- Data freshness: cache_age empty (fresh pull reported by connector).

### Instagram
- Existing connected accounts checked: `pouya_pzh` and `sushi_show_live`.
- Requested content metrics: media reach, views, likes, comments and saves over the last 28 days.
- Both reads returned a single account/date row (2026-12-22) with all requested media metrics null.
- This is **unavailable/insufficient content data**, not evidence of zero reach or zero engagement.

## 2. Interpretation
- YouTube is confirmed to be the **SUSHI SHOW** channel, resolving the prior identity uncertainty.
- The observed YouTube view volume is low for the requested period. The available data does not establish why.
- Instagram performance cannot be evaluated from this pull because the returned metrics are null.
- No publishing, account changes, comments, DMs or customer outreach were performed.

## 3. Ready-to-produce short concept (English-first)

**Working title:** Sushi’s Three-Cup Mystery

**Hook (0–3s):**
Sushi stares at three identical cups. On-screen text: “Can Sushi solve the mystery?”

**Beat 1 (3–7s):**
Lexi, wearing her blue bandana, looks unimpressed. Text: “One cup. One secret. Three suspects.”

**Beat 2 (7–15s):**
Sushi carefully sniffs the cups, pauses, then looks directly at the camera as if asking the audience for help.

**Beat 3 (15–22s):**
Lexi points her nose toward one cup. Sushi makes a dramatic choice. Keep the reveal playful and visually clear; do not show unsafe food or force either dog to consume anything.

**CTA (22–26s):**
Text/voice: “Did you guess right? Comment A, B, or C!”

**Production notes:**
- Preserve the approved Sushi and Lexi appearance and the approved rooftop studio direction.
- Keep Sushi at the table; cups stay on the tabletop.
- Use clear English subtitles and quick visual cuts.
- This is a script/production brief only. No video or audio has been generated.

## 4. Verification
- GitHub branch and artifact write: completed.
- Artifact read-back: pending until connector verification.
- Runtime/video generation and channel publishing: **NOT TESTED**.
- Cost/credits: no paid operation was initiated; connector credit consumption is not exposed by the read result.

## 5. Next actions
1. Inspect why Instagram content metrics are null and confirm the account has eligible media insights, without changing its connection.
2. Produce a short proof-of-concept video only after checking available generation credits and approved assets.
3. Review the YouTube content-level retention data once there are sufficient non-null observations.
