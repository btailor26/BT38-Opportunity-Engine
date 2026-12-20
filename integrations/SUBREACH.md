# Subreach: discovery and reply drafts only

Upstream: [Subreach](https://github.com/niihhhall/subreach), pinned at `03ab3d0f7c90c0ec4f361d4d33595706363882a0` as the optional `integrations/subreach` submodule.

This is a test-branch integration candidate, not a running service. Nothing here installs it, starts scheduled jobs, connects accounts, or posts. Do not configure Subreach with any posting or messaging credentials. Use only read-only discovery from sources authorized for BT38's purpose; exercise the bundled mock for offline testing.

## What was verified

Five targeted offline checks passed on this revision: discovery-to-draft queue, deduplication, rules checking, simulated reply detection, and data persistence. A sender dry run made no external write. A separate approval test failed: an unapproved draft reached the simulated sender. Treat all source drafts and statuses as advisory, never as human approval.

## Handoff to the Opportunity Engine

Import a source identifier, canonical public thread URL, source timestamp, concise evidence, relevance, and optional proposed public reply into one BT38 opportunity record. Deduplicate by platform plus source identifier. Every imported record must begin as `pending_review`; ignore any source-side approved, sent, or delivery fields. Do not ingest credentials or private messages in this phase.

The BT38 approval queue, not Subreach, controls outward actions. Link and validate the import with fixture data first, then verify one genuinely relevant lead through a permitted read-only connection. Publishing will require a separate authorized connector, explicit approval of the exact reply and destination, and a verified result linked to the same record. These connections are not yet active.
