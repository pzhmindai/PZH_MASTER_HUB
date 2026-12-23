# Sushi Show — live analytics review
Date: 2026-12-23
Source: Windsor.ai read-only pulls from already-connected YouTube and Instagram accounts.
Window: 2026-11-25 through 2026-12-22 (28 daily dates).
No account settings, content, or publishing actions were changed.

## Verified YouTube snapshot
- Connected channel title: SUSHI SHOW
- Channel totals returned by a separate aggregate pull: 293 subscribers, 59,383 lifetime views, 103 videos.
- Daily video analytics returned 26 rows with 26 views in total across the requested 28-day window.
- Estimated watch time across those rows: 2 minutes.
- Subscribers gained/lost in returned video rows: 0 / 0.
- Daily rows are sparse: several dates have no row; do not infer missing dates are zero.
- The per-video `video_view_count` field is non-additive and represents lifetime counts; do not sum it.

## Verified Instagram snapshot
- Connected account: `sushi_show_live`
- Account-level pull returned 28 date rows. Reach, views and total interactions were 0 in every returned row.
- Follower-count field was null throughout.
- A separate media metadata pull returned null media ID, timestamp, type, caption and permalink; media likes/comments were returned as 0.
- Treat this as a connector/API observability limitation or a possible zero-activity result, not proof that the account had no audience. No individual post-level performance could be verified.

## Interpretation and safe next actions
1. The connected YouTube channel is identifiable and has an established archive, but the latest 28-day daily performance returned by the connector is very low (26 views, 2 estimated watch minutes).
2. Instagram currently provides no usable post-level records for `sushi_show_live`; avoid making content decisions based on the apparent zeros alone.
3. Before investing in a new production workflow, verify the Instagram account's professional-account/insights permissions and the connector's supported metrics in a read-only diagnostic. Do not reconnect or change account settings automatically.
4. For the next creative experiment, use one short, clearly branded Sushi-hosted format with a strong first-second visual hook and one simple audience choice. Keep the approved Sushi/Lexi/studio references unchanged. This is a proposed draft direction, not a claim that a video was produced.

## Test and cost status
- Windsor.ai read-only pulls: completed successfully; no cache age reported.
- GitHub artifact read-back: to be verified after commit.
- Video production, publishing, Instagram permission diagnosis, and local agent runtime: NOT TESTED.
- No purchase, paid operation, account change, or new connection was made. Windsor internal credit consumption was not exposed by the connector.

## Blockers
- Instagram post-level metadata and follower count are unavailable in the returned data.
- No verified local Windows connection or persistent PZH agent runtime is available in this run.
- No automated end-to-end execution test was available.
