# Local BT38 intelligence pilot

This additive runner connects the original, fingerprint-verified 100,000 expressions to a self-hosted SearXNG JSON search endpoint. Optional local Ollama analysis extracts source-grounded suggestions. The prospect engine, four qualification gates, history, ContentSkills, production and existing schedules remain unchanged. Nothing sends, posts, creates leads, or calls a paid API. This is a first-stage research queue, not proof of a complete cross-platform intelligence service.

## 1. Start free local services (one-time)

Run the commands from the repository's root on a machine with Python 3.10+ (3.12 recommended) and Docker Engine or Podman installed. Use a suitable free/open container runtime; do not buy hosting, search credits or a new subscription.

```bash
python research/content_intelligence/setup_searxng.py
# Or use the Podman runtime:
# python research/content_intelligence/setup_searxng.py --runtime podman
```

The helper creates a random service secret and configuration in your home directory, downloads the official SearXNG container and binds its port to **127.0.0.1 only**. It uses the upstream rolling image tag; review and pin a tested image digest before production. Do not expose this service publicly. Existing settings are never overwritten. If a container already exists, start it with `docker start bt38-searxng` (or `podman start bt38-searxng`). Check the local UI at http://127.0.0.1:8080 and run a small manual search. SearXNG forwards search expressions to external indexes; neither complete search privacy nor unlimited upstream requests is guaranteed. Respect provider restrictions and do not rotate hosts to bypass rate limits. Do not configure paid engines or API keys.

If you want local AI, install Ollama separately, disable its cloud functionality (set `OLLAMA_NO_CLOUD=1` before starting it), and install an open-weight model that fits the machine's RAM/GPU. Check `ollama list` for the exact local model name. No Ollama model is downloaded automatically and no cloud account/token is needed. A local endpoint is not a substitute for confirming that the server is configured to run offline inference only.

References: [SearXNG Search API](https://docs.searxng.org/dev/search_api.html), [container setup](https://docs.searxng.org/admin/installation-docker), [Ollama chat API](https://docs.ollama.com/api/chat), [structured output](https://docs.ollama.com/capabilities/structured-outputs).

## 2. Run a bounded pilot

```bash
python -m unittest discover -s tests -v
python research/content_intelligence/generate_searches.py --verify
python research/content_intelligence/intelligence.py --run-id pilot-content --lane content --limit 10
python research/content_intelligence/intelligence.py --run-id pilot-commercial --lane commercial --limit 10
```

The default content lane asks for roughly the previous day; commercial asks for seven days. Each real request records its own UTC cutoff. Index date filters are hints, not proof of original publication or continued availability. The first ten selected queries span the ten configured routes when each has an eligible query. Each social query uses a site filter; it is not a native social search. A returned profile, search page or unrelated domain is not counted as a matched post. Web/community results are not proof of full regional or specialist coverage. The first pilot uses each route's primary domain, not all alternate domains.

For an optional AI-assisted run, specify the exact locally installed model, such as:

```bash
python research/content_intelligence/intelligence.py --run-id pilot-ai --lane content --limit 10 --model LOCAL_MODEL_NAME --ai-limit 3
```

The default path needs no AI or model/API quota at all. With a model, at most three (configurable to ten) relevant hits are analysed in one invocation. The model receives search-result text only and has no tools. A proposed company must appear in the text, and the returned evidence quote must be literal. AI suggestions are unverified. Ranking is a preliminary lexical heuristic based on existing BT38 category terms and buying phrases; there is no claim of model-validated relevance or company identity. The model is optional and the report exposes whether analyses succeeded.

## 3. Resume and inspect

```bash
python research/content_intelligence/intelligence.py --run-id pilot-content --lane content --limit 10
python research/content_intelligence/intelligence.py --run-id pilot-content --lane content --limit 10 --retry-incomplete
python research/content_intelligence/intelligence.py --run-id pilot-content --lane content --report-only
```

Reuse the run ID to resume. A separate lane needs a separate ID. SQLite checkpoints and reports are private and stay outside the repo at `~/.bt38-intelligence/checkpoints.sqlite3`. Each invocation is capped at 100 searches with at least two seconds between requests; the default is ten. Run only one instance at a time. A block/error stops the current invocation rather than repeatedly hammering an unavailable service; retry only after investigating. Partial results retain upstream errors. Legacy pooled content-index responses are skipped by default in the initial sweep, but are not recognised as independently verified posts. Completed IDs in earlier local runs in the same lane are also skipped by default. Use `--revisit-legacy` with a new run ID to explicitly revisit prior successes for a new current window. Restrict further with `--platform` or `--batch` if appropriate.

Results include per-query UTC timestamps, exact query, source URLs, source engine, raw index hit count, blocked/partial/empty status, route match, deduplicated relevant links, research-only score, and date hints. The ten highest-scored relevant URLs are a triage queue, **not** a final list of content references, commercial leads or qualified opportunities. Upstream provider cost and coverage are not measured. No inferred popularity metrics, matched-age creator baselines, affected-company counts, source timestamps, budget or contact routes are claimed. A human or separate permitted source-specific verification layer must establish all required evidence under the existing repository policy. No automatic publishing, outreach, inbox processing, changes to permanent research history or new schedule.

## Validation status

The local automated tests use a controlled HTTP fixture to exercise JSON search, query routing, partial upstream responses, rate failures, deduplication, local AI schema/evidence validation and persistent checkpoints. They are not live provider tests. Complete an actual small pilot on the target machine before scaling or classifying any real signals.
