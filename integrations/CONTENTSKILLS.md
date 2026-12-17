# ContentSkills — BT38 Media

Pinned upstream: https://github.com/blotato/contentskills/tree/003a60a6f9135980ea519210d33c5bf113b76329

Local-only optional video production dependency. On the Razer laptop, initialise the submodule (`git submodule update --init integrations/contentskills`), review the upstream setup, then open the submodule folder in Codex and say `set me up`. Full setup requires Node 22+, FFmpeg and uv; use the full version for editing supplied clips. No paid APIs, cloud GPU, paid publishing or external upload by default. Do not install or render from scheduled GitHub workflows. ContentSkills edits supplied media and makes storyboard-based videos; it is not a replacement for live-action video generation. Upstream requires human storyboard approval before rendering. Preserve existing publication and outreach approvals.

Input: validated Opportunity Engine topic, source evidence, script and licensed clips. Output: locally reviewed vertical MP4, 1080x1920, 30fps, H.264/AAC; verify audio/caption sync, continuity, safe zones (top 270, bottom 672, left 65, right 160), and visual quality. Use a short benchmark first on the GTX 1650 Ti 4GB; no hardware performance claim until tested. Keep local assets, credentials and generated media outside tracked source. No change to existing engine schedules, prospect state or production deployment.
