# ContentSkills — BT38 Media

Pinned upstream: https://github.com/blotato/contentskills/tree/003a60a6f9135980ea519210d33c5bf113b76329

Local-only optional video production dependency. On the Razer laptop, initialise the submodule (`git submodule update --init integrations/contentskills`), review the upstream setup, then open the submodule folder in Codex and say `set me up`. Full setup requires Node 22+, FFmpeg and uv; use the full version for editing supplied clips. No paid APIs, cloud GPU, paid publishing or external upload by default. Do not install or render from scheduled GitHub workflows. ContentSkills edits supplied media and makes storyboard-based videos; it is not a replacement for live-action video generation. Upstream requires human storyboard approval before rendering. Preserve existing publication and outreach approvals.

Input: validated Opportunity Engine topic, source evidence, script and licensed clips. Output: locally reviewed vertical MP4, 1080x1920, 30fps, H.264/AAC; verify audio/caption sync, continuity, safe zones (top 270, bottom 672, left 65, right 160), and visual quality. Use a short benchmark first on the GTX 1650 Ti 4GB; no hardware performance claim until tested. Keep local assets, credentials and generated media outside tracked source. No change to existing engine schedules, prospect state or production deployment.

## Full local installation

From the Opportunity Engine checkout on `integration/contentskills`:

```sh
git submodule update --init integrations/contentskills
cd integrations/contentskills
npm run setup
npm start
```

Use the plain setup command, without `--lite` or `--stack`. The full local setup installs the footage transcriber and example/gallery assets. The first transcription downloads the local speech model; a normal local editing run does not require a paid AI API. Keep the local studio bound to loopback. Do not expose it publicly or use local no-account mode as a hosted multi-user service.

## Verification on 17 December 2026

The pinned full installer finished on the Dot cloud computer. All 704 Git LFS assets were present. The bundled headless browser opened a test document with its sandbox enabled, and the local API and agent connection responded. The editor's web UI is a separate check, not implied by the API result.

With a local fixture, the pinned pipeline transcribed 22 words, cut a 13.9-second clip to 7.1 seconds, and exported an MP4 that decoded successfully. It also generated a contact sheet and pacing measurements from a local reference video. These are installation tests, not an assessment of the creative quality of those edits.

The existing GitHub Actions runs remain Lite benchmarks. The full installation is on the computer, not a change to the submodule pin, Opportunity Engine schedules, hosting, or publishing.
