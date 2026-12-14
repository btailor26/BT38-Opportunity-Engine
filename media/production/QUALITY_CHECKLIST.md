# BT38 quality gate

## Automated (host)

- Reject malformed/unknown presets, unsafe input paths, out-of-range data and missing narration, voices, stage labels or source fields.
- Master: 1080 × 1920, 9:16 / square pixels, 30 fps, H.264 progressive 4:2:0 BT.709, stereo AAC around 128 kbps at 48 kHz; exactly one picture and one audio stream, valid duration/frame count and non-silent audio on narrated stories.
- MP4 metadata before media (fast start), no edit lists, file fits the 20 MiB ChatGPT desktop attachment threshold, both streams decode end-to-end. Motion proof additionally checks sustained decoded pixel change in the subject region.
- 30 fps export is not a claim of 30 different source poses when the renderer is run on twos. Record both frame rates.
- 1080 safe box: x=65–920, y=270–1248. 9:16 master plus central 3:4 and 1:1 matching cover checks. Changing the optional world motion tracks requires checking focal objects as well as captions.

## Visual/editorial (approve before release)

- Check the exact resolved brief and source ledger. Illustrative figures, scenes and brands are not real customer data or growth results.
- Verify that the cut tells a complete **Past → Present → Transformation → Future** story. The change must be visible, the outcome clear, and the closing beat should still deliver the payoff.
- **Engagement release gate:** Every Reel, Short and long-form export includes a short, natural request to follow, like, share or repost. Record the wording, timecode and whether it is spoken, on screen or both. Rotate the wording across releases. Confirm the request comes after the hook, does not compete with narration or important action, and leaves the payoff intact. Verify text contrast, legibility, timing and safe-zone placement on the rendered export; verify spoken delivery against the finished mix.
- Reject unrequested logos or watermarks, branded introductions or endings, sales pitches and website promotion. Check the approved brief for any explicit logo or watermark exception. Narration must remain professional and visual quality consistent throughout.
- Watch each part of the master with its finished mix. Compare the captions and spoken words; optional offline ASR assists with verifying content, but does not judge performance, pronunciation or intelligibility by itself.
- At opening, midpoint and payoff check character posture, arms/feet/hand contact, product orientation and safe outlines; image itself never zooms or stretches. Check the camera move is a world-space move rather than scaling a still.
- Check one thing is perceptibly changing every 1–2 seconds: a movement, action, revelation or cut, not decorative noise. Monitor exposure, depth, readable counters, physical scale, low distraction, stock-hold polarity and destination updates.
- Review audio, titles and outcomes at least once without the storyboard. If it is unclear where an item went or why it moved, fix the shot. Cover text must fit both crops. Keep an editorial approval sign-off separate from technical QA.

## Publisher settings

- [YouTube Shorts](https://support.google.com/youtube/answer/15424877): vertical master. These three cuts are under a minute, but use cleared sound regardless.
- [TikTok](https://developers.tiktok.com/docs/en/content-posting-api-media-transfer-guide): MP4/H.264 within published settings; [review AI labelling for synthetic narration](https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content).
- [Instagram Reels](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media#reels-specs) and [Facebook Reels](https://developers.facebook.com/documentation/video-api/guides/reels-publishing): use Reels, apply the relevant [AI disclosure](https://about.fb.com/news/2024/02/labeling-ai-generated-images-on-facebook-instagram-and-threads/); check cover/feed crop.
- [LinkedIn](https://www.linkedin.com/help/linkedin/answer/a7174587): native page video, use the same MP4; preview overlay on the specific posting screen.
- Dimensions and codecs are checked locally against guidance. Account access, live processing, scheduling controls, policy eligibility and distribution are not verified by this gate.
