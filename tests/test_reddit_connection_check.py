import io
import json
import unittest
from unittest.mock import Mock
from engine.reddit_connection_check import check, BASE

ENV = {"BT38_REDDIT_USE_AUTHORIZED": "1", "BT38_REDDIT_CONNECTION_ID": "ca_test123", "COMPOSIO_API_KEY": "fixture"}
def reply(toolkit="reddit", status="ACTIVE", id="ca_test123"):
    return Mock(return_value=io.BytesIO(json.dumps({"id": id, "toolkit": {"slug": toolkit}, "status": status}).encode()))

class ConnectionCheckTests(unittest.TestCase):
    def test_no_request_before_authorization(self):
        opener = Mock()
        self.assertTrue(check({}, opener).startswith("blocked:"))
        opener.assert_not_called()

    def test_only_one_read_only_account_check(self):
        opener = reply()
        self.assertTrue(check(ENV, opener).startswith("active:"))
        opener.assert_called_once()
        request = opener.call_args.args[0]
        self.assertEqual(request.get_method(), "GET")
        self.assertEqual(request.full_url, BASE + "ca_test123")

    def test_wrong_inactive_or_unexpected_account_is_not_accepted(self):
        for opener in (reply(toolkit="gmail"), reply(status="INITIATED"), reply(id="ca_other")):
            self.assertFalse(check(ENV, opener).startswith("active:"))
