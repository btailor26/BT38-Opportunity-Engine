import contextlib
import importlib
import io
import json
import sqlite3
import sys
import tempfile
import threading
import unittest
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "research/content_intelligence"))
intel = importlib.import_module("intelligence")
POLICY = json.loads((ROOT / "config/policy.json").read_text())
TOPICS = json.loads((intel.LIB / "search_library.json").read_text())["topics"]
ROW = ("CI000001", "YouTube", 1, "Shared stock and orders", "Real challenge", "small business SKU management problems")
EXAMPLE = {"url": "https://www.youtube.com/shorts/abcdefghijk?si=abc",
           "title": "Small business SKU management and stock problems",
           "content": "We need help with SKU management at Example Retail.",
           "publishedDate": "2026-12-18T10:00:00Z", "engines": ["test"], "views": 1000000}
FIXTURE = {
    "results": [EXAMPLE, dict(EXAMPLE, url="https://youtu.be/abcdefghijk"),
                dict(EXAMPLE, url="https://youtube.com/@profile"),
                dict(EXAMPLE, url="https://example.com/unrelated")],
    "unresponsive_engines": [],
}


class Service(BaseHTTPRequestHandler):
    response = FIXTURE
    code = 200
    calls = []
    reply = {"topic": "SKU management", "company": "Example Retail",
             "evidence_quote": "SKU management at Example Retail", "research_next": "Check original publication."}

    def log_message(self, *args):
        pass

    def send_json(self, payload, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(payload).encode())

    def do_GET(self):
        self.calls.append(self.path)
        if self.path == "/api/tags":
            self.send_json({"models": [{"name": "local:latest"}]})
        else:
            self.send_json(self.response, self.code)

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.calls.append((self.path, body))
        self.send_json({"message": {"content": json.dumps(self.reply)}})


class IntelligenceTests(unittest.TestCase):
    def setUp(self):
        Service.response = FIXTURE
        Service.code = 200
        Service.calls = []
        Service.reply = {"topic": "SKU management", "company": "Example Retail",
                         "evidence_quote": "SKU management at Example Retail", "research_next": "Check original publication."}
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Service)
        self.worker = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.worker.start()
        self.base = f"http://127.0.0.1:{self.server.server_port}"

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.worker.join()

    def test_live_http_contract_index_not_verification(self):
        result = intel.search_one(self.base, ROW, "content", POLICY, TOPICS)
        self.assertEqual(result["status"], "index-response")
        self.assertEqual(result["result_count"], 4)
        self.assertEqual(result["matched_count"], 1)
        self.assertEqual(result["relevant_count"], 1)
        hit = result["findings"][0]
        self.assertEqual(hit["url"], "https://www.youtube.com/watch?v=abcdefghijk")
        self.assertIsNone(hit["engagement_metrics"])
        self.assertFalse(hit["breakout_verified"])
        self.assertFalse(hit["contact_ready"])
        self.assertIsNone(hit["verified_company"])
        self.assertIsNone(hit["verified_publication_timestamp"])
        query = parse_qs(urlsplit(Service.calls[0]).query)
        self.assertEqual(query["q"], ["site:youtube.com small business SKU management problems"])
        self.assertEqual(query["time_range"], ["day"])
        self.assertEqual(query["format"], ["json"])

    def test_commercial_uses_week(self):
        intel.search_one(self.base, ROW, "commercial", POLICY, TOPICS)
        self.assertEqual(parse_qs(urlsplit(Service.calls[0]).query)["time_range"], ["week"])

    def test_blocked_partial_empty_are_distinct(self):
        Service.response = {"results": [], "unresponsive_engines": [["engine", "CAPTCHA"]]}
        self.assertEqual(intel.search_one(self.base, ROW, "content", POLICY, TOPICS)["status"], "blocked")
        Service.response = {"results": [EXAMPLE], "unresponsive_engines": [["engine", "CAPTCHA"]]}
        self.assertEqual(intel.search_one(self.base, ROW, "content", POLICY, TOPICS)["status"], "index-partial")
        Service.response = {"results": [], "unresponsive_engines": []}
        self.assertEqual(intel.search_one(self.base, ROW, "content", POLICY, TOPICS)["status"], "index-empty")
        Service.code = 429
        blocked = intel.search_one(self.base, ROW, "content", POLICY, TOPICS)
        self.assertEqual(blocked["status"], "blocked")
        self.assertIsNone(blocked["result_count"])

    def test_rejects_remote_endpoint_and_unsafe_url(self):
        with self.assertRaises(ValueError):
            intel.local_json("https://example.com", "/search")
        self.assertEqual(intel.canonical_url("javascript:alert(1)"), "")
        self.assertEqual(intel.canonical_url("https://example.com@evil.test/a"), "")
        self.assertEqual(intel.canonical_url("https://www.upwork.com/jobs/123"), "")
        self.assertEqual(intel.canonical_url("https://example.com/a?utm_source=xyz&x=1#foo"), "https://example.com/a?x=1")

    def test_round_robin_and_existing_ids(self):
        rows = intel.generate_searches.build()
        old = intel.historical_ids()
        self.assertTrue(old)
        selected = intel.select_rows(rows, 10, old)
        self.assertEqual(set(r[1] for r in selected), set(intel.SITES))
        self.assertFalse(set(r[0] for r in selected) & old)
        self.assertEqual(len(selected), 10)

    def test_ai_quote_and_company_are_validated(self):
        hit = intel.search_one(self.base, ROW, "content", POLICY, TOPICS)["findings"][0]
        valid = intel.analyse(self.base, "local", hit)
        self.assertEqual(valid["status"], "unverified_suggestion")
        self.assertEqual(valid["company"], "Example Retail")
        self.assertEqual(Service.calls[-1][0], "/api/chat")
        self.assertFalse(Service.calls[-1][1]["stream"])
        self.assertNotIn("tools", Service.calls[-1][1])
        Service.reply = dict(Service.reply, company="Invented Corporation")
        self.assertEqual(intel.analyse(self.base, "local", hit)["status"], "error")
        Service.reply = dict(Service.reply, evidence_quote="Invented quote")
        self.assertEqual(intel.analyse(self.base, "local", hit)["status"], "error")

    def test_checkpoint_resume_no_duplicate_or_state_write(self):
        tracked = [ROOT / "data/prospects.json", ROOT / "data/exclusions.json", ROOT / "inbox/candidates.json"]
        before = [p.read_bytes() for p in tracked]
        with tempfile.TemporaryDirectory() as tmp:
            dbpath = str(Path(tmp) / "test.sqlite3")
            args = ["--run-id", "test", "--db", dbpath, "--searxng", self.base, "--platform", "YouTube", "--limit", "1"]
            def run(extra=()):
                captured = io.StringIO()
                with contextlib.redirect_stdout(captured), patch.object(intel.generate_searches, "build", return_value=[ROW]):
                    rc = intel.main(args + ["--revisit-legacy"] + list(extra))
                return rc, json.loads(captured.getvalue())
            rc, first = run()
            self.assertEqual(rc, 0)
            self.assertEqual(first["attempted_this_invocation"], 1)
            self.assertEqual(first["unique_index_urls"], 1)
            self.assertEqual(first["verified_breakouts"], 0)
            self.assertEqual(first["contact_ready"], 0)
            self.assertEqual(first["distinct_queries_checkpointed_in_run"], 1)
            self.assertEqual(run()[1]["attempted_this_invocation"], 0)
            self.assertEqual(run(["--report-only"])[1]["attempted_this_invocation"], 0)
            self.assertEqual(len(Service.calls), 1)
            with sqlite3.connect(dbpath) as db:
                self.assertEqual(db.execute("SELECT COUNT(*) FROM checkpoints").fetchone()[0], 1)
        self.assertEqual(before, [p.read_bytes() for p in tracked])

    def test_provider_date_is_never_verified(self):
        at = datetime(2026, 12, 18, 12, tzinfo=timezone.utc)
        hit = intel.evaluate_result(EXAMPLE, ROW, POLICY, TOPICS, at, at - timedelta(days=1))
        self.assertEqual(hit["index_date_hint"], "index_indicates_in_window")
        self.assertIsNone(hit["verified_publication_timestamp"])
        old = intel.evaluate_result(dict(EXAMPLE, publishedDate="2026-12-01T10:00:00Z"),
                                    ROW, POLICY, TOPICS, at, at - timedelta(days=1))
        self.assertEqual(old["index_date_hint"], "index_indicates_outside_window")


if __name__ == "__main__":
    unittest.main()
