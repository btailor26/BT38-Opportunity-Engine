import csv
import io
import unittest
from engine.import_subreach import import_export

HEADER = ["post_id", "subreddit", "author", "priority", "fit", "intent", "verdict", "url", "title", "draft"]
ROW = ["abc123", "shopify", "fixture_user", "40", "60", "60", "approved", "https://www.reddit.com/r/shopify/comments/abc123/example/", "One, two", 'One line\nA "second" line']

def fixture(row):
    f = io.StringIO()
    writer = csv.writer(f)
    writer.writerow(HEADER)
    writer.writerow(row)
    f.seek(0)
    return f

class ImportTests(unittest.TestCase):
    def setUp(self):
        self.queue = {"version": 1, "items": []}

    def test_always_pending(self):
        result = import_export(fixture(ROW), self.queue, "sample")
        self.assertEqual(result["added"], 1)
        item = self.queue["items"][0]
        self.assertEqual(item["status"], "pending_review")
        self.assertIsNone(item["approved_at"])
        self.assertEqual(item["delivery_status"], "not_sent")
        self.assertEqual(item["proposed_reply"], ROW[-1])
        self.assertNotIn("author", item)
        self.assertEqual(result["external_actions"], 0)

    def test_reimport_does_not_replace_prior_item(self):
        import_export(fixture(ROW), self.queue, "sample")
        changed = ROW[:-1] + ["Changed draft"]
        result = import_export(fixture(changed), self.queue, "sample")
        self.assertEqual(result["duplicates"], 1)
        self.assertEqual(self.queue["items"][0]["proposed_reply"], ROW[-1])

    def test_rejects_unrelated_url_or_wrong_thread(self):
        for url in ["https://example.org/r/shopify/comments/abc123/", "https://www.reddit.com/r/shopify/comments/xyz/"]:
            row = ROW.copy()
            row[7] = url
            self.assertEqual(import_export(fixture(row), self.queue, "sample")["skipped"], 1)

    def test_rejects_incorrect_header(self):
        with self.assertRaises(ValueError):
            import_export(io.StringIO("wrong,header\n"), self.queue, "sample")
