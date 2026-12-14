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

## Transcript-only pilot

Twelve topic searches returned 1,200 entries and 1,165 unique video IDs after
deduplication. Those are discovery counts. Three public caption tracks were retrieved
and reviewed for this pilot. No video or caption files are included in the repository.

| Source | Transcript observation | Rule to try |
| --- | --- | --- |
| [Beginning Graphic Design: Typography](https://www.youtube.com/watch?v=sByzHoiYFX0), 1:31–2:56 | A display face can carry a short title. A family with useful size and weight contrast can do the rest. | When an expressive heading needs a display face, keep it to short text and test wrapping. For forms and documentation, try weight and spacing in the existing family first. |
| [Hierarchy in design](https://www.youtube.com/watch?v=0O7wh92y32Y), 1:09–2:42 | Decide the first, next, and final items before choosing which elements to make larger or bolder. | Write the intended reading order before styling an editorial page. For a task screen, name the first decision and next action. Use placement, spacing, size, or weight to make that order clear. |
| [Hierarchy in Design: Typography, Scale & Layout Explained](https://www.youtube.com/watch?v=H6VTzP2rq94), 0:22–1:38 | Relative size directs attention and needs to reflect what the designer wants noticed first. | Use a scale jump when one element should dominate. If items need equal attention for comparison, use a consistent scale and align labels and values. |

These notes support decisions about verbalized principles. A caption track alone
cannot verify whether the video demonstrates the stated result visually.

## Second captions-only batch

Of 24 candidates across 12 topics, 20 returned usable English caption tracks.
The two observations below were checked against their caption passages.

- **Native text in a settings screen.** Apple explains how system text styles express
  hierarchy across screen conditions. Use the platform's title, body, and caption
  roles when controls and settings need to read consistently. Reserve custom type
  for branded content and verify the reading order and wrapping at accessibility
  sizes. In an iOS notification screen, a large system title and readable group
  labels carry the hierarchy without a decorative display font. [Apple WWDC25, 14:04–15:15](https://www.youtube.com/watch?v=dGcqqA3Sl-o&t=844s)
- **Edge lighting in a product render.** The speaker describes using a rim light
  to separate the subject edge and discusses light size when shaping a reflection.
  If the silhouette disappears against the ground, preview an edge light or adjust
  the background before applying a glow. Check the exported asset at its intended
  size on the actual page ground. If the product already separates naturally,
  keep its existing lighting. [Blender product lighting tutorial, 2:04–2:46 and 6:04–6:14](https://www.youtube.com/watch?v=ZYk3OOf-gBk&t=124s)
