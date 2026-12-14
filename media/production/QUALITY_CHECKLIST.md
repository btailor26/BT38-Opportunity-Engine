# BT38 quality gate

## Automated (host)

- Reject malformed/unknown presets, unsafe input paths, out-of-range data and missing narration, voices, stage labels or source fields.
- Master: 1080 × 1920, 9:16 / square pixels, 30 fps, H.264 progressive 4:2:0 BT.709, stereo AAC around 128 kbps at 48 kHz; exactly one picture and one audio stream, valid duration/frame count and non-silent audio on narrated stories.
- MP4 metadata before media (fast start), no edit lists, file fits the 20 MiB ChatGPT desktop attachment threshold, both streams decode end-to-end. Motion proof additionally checks sustained decoded pixel change in the subject region.
- 30 fps export is not a claim of 30 different source poses when the renderer is run on twos. Record both frame rates.
- 1080 safe box: x=65–920, y=270–1248. 9:16 master plus central 3:4 and 1:1 matching cover checks. Changing the optional world motion tracks requires checking focal objects as well as captions.

## Visual/editorial (approve before release)

- Compare composition, legibility, shot rhythm and narration against **Your Parcel Is Late — Live Action YouTube Short**. Check every close-up, track, push-in and pullback has a clear subject and preserves detail, proportions and readable text.

- Check the exact resolved brief and source ledger. Illustrative figures, scenes and brands are not real customer data or growth results.
- Verify that the cut tells a complete **Past → Present → Transformation → Future** story. The change must be visible, the outcome clear, and the closing beat should still deliver the payoff.
- **Engagement release gate:** Every Reel, Short and long-form export includes a short, natural request to follow, like, share or repost. Record the wording, timecode and whether it is spoken, on screen or both. Rotate the wording across releases. Confirm the request comes after the hook, does not compete with narration or important action, and leaves the payoff intact. Verify text contrast, legibility, timing and safe-zone placement on the rendered export; verify spoken delivery against the finished mix.
- Reject unrequested logos or watermarks, branded introductions or endings, sales pitches and website promotion. Check the approved brief for any explicit logo or watermark exception. Narration must remain professional and visual quality consistent throughout.
- Watch each part of the master with its finished mix. Compare the captions and spoken words; optional offline ASR assists with verifying content, but does not judge performance, pronunciation or intelligibility by itself.
- At opening, midpoint and payoff check character posture, arms/feet/hand contact, product orientation and safe outlines; the artwork never stretches. For photographic edits, verify that any intentional reframing follows a clear focal point and is not a substitute for real physical motion.
- Check one thing is perceptibly changing every 1–2 seconds: a movement, action, revelation or cut, not decorative noise. Monitor exposure, depth, readable counters, physical scale, low distraction, stock-hold polarity and destination updates.
- Review audio, titles and outcomes at least once without the storyboard. If it is unclear where an item went or why it moved, fix the shot. Cover text must fit both crops. Keep an editorial approval sign-off separate from technical QA.

## Required Reel and Short checks

- Review the seven beats in order: **Hook → Order / Event → BT38 system sync → Delivery / Action → Transformation → Payoff → Engagement request**. The customer and consequence, not the software, carry the story. Use a clear illustrative label for staged orders, customers or interfaces.
- Look for one small, legible system moment that proves the intended action in the story. Match source and destination identifiers where relevant. Do not use an animated confirmation as evidence of a real integration, live order or measured outcome.
- Play the value beat with sound: an audible value cue, a floating money or value graphic, and a short on-screen status all align with the benefit shown. Verify any amount or quantified claim; omit unsupported numbers.
- Check the camera follows the blocking, lighting is bright, clean and consistent, and hands and props really move when the action requires it. Reject a sliding or rotating prop over a frozen person when hand interaction is essential.
- The engagement request lands after the payoff, over a continuing shot or action rather than a branded closing card. Confirm legibility inside the safe zone and clear audio.

## Publisher settings

- [YouTube Shorts](https://support.google.com/youtube/answer/15424877): vertical master. These three cuts are under a minute, but use cleared sound regardless.
- [TikTok](https://developers.tiktok.com/docs/en/content-posting-api-media-transfer-guide): MP4/H.264 within published settings; [review AI labelling for synthetic narration](https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content).
- [Instagram Reels](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media#reels-specs) and [Facebook Reels](https://developers.facebook.com/documentation/video-api/guides/reels-publishing): use Reels, apply the relevant [AI disclosure](https://about.fb.com/news/2024/02/labeling-ai-generated-images-on-facebook-instagram-and-threads/); check cover/feed crop.
- [LinkedIn](https://www.linkedin.com/help/linkedin/answer/a7174587): native page video, use the same MP4; preview overlay on the specific posting screen.
- Dimensions and codecs are checked locally against guidance. Account access, live processing, scheduling controls, policy eligibility and distribution are not verified by this gate.
