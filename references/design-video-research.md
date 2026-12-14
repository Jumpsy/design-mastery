# Design video research

The first pass reviewed 11 usable transcripts out of 12 attempted. Use the same evidence standard for a larger corpus. Count discovery, usable evidence, and reviewed material separately. [First pass](youtube-design-transcripts-notes.md)

## Collect 1,000 distinct candidates

1. Start with creator-owned or conference playlists across typography, layout, product UI,
   accessibility, motion, Apple platforms, and 3D. Record the playlist URL, publisher,
   topic, language, and permission basis for any media or caption use.
2. For YouTube metadata, enumerate each approved playlist via the official Data API.
   Call `playlistItems.list` with `part=contentDetails,snippet`, `playlistId`, and
   `maxResults=50`, then follow `nextPageToken`. Join on the video ID, deduplicate
   across playlists, and report totals per topic. Stop when the corpus has 1,000
   distinct candidates with enough representation across topics. [API reference](https://developers.google.com/youtube/v3/docs/playlistItems/list)
3. Capture title, publisher, video ID, URL, publication date, topic, and review state.
   Cache metadata and retry rate-limited pulls with backoff. Count videos with unavailable
   material separately and sample additional sources where coverage is thin.
4. For transcript analysis, use creator-published transcripts, supplied caption files,
   or licensed material. YouTube's caption download endpoint requires permission to edit
   the video. Leave restricted material in the discovery catalog and review permitted
   videos manually with timecodes. [Caption API permissions](https://developers.google.com/youtube/v3/docs/captions/download)

## Turn observations into rules

Review the relevant frames as well as the words. For spacing, hierarchy, contrast,
focus, and motion, record what happens at the cited timecode, since captions alone
cannot show the implementation. Use this format for each proposed rule:

| Field | Example |
| --- | --- |
| Source | Publisher, video URL, time range, transcript or visual review |
| Use when | A compact task switches between a small number of mutually exclusive views |
| Avoid when | Destinations are primary routes or labels no longer fit under text scaling |
| Alternative | Use system tabs for top-level destinations or a labeled list when labels need room |
| Verification | Test text scaling, keyboard or accessibility focus, and pointer or touch input as supported |

Publish original summaries and source links. Keep transcript text and source captures
out of the rulebook unless the source licenses republication. Prefer corroboration from
independent sources or current platform guidance. Record contrary examples and narrow
the rule to the conditions both sources support. Exercise each new rule against one
brief where it should apply and one where it should be skipped before merging it.
