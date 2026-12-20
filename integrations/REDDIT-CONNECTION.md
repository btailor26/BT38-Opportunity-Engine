# Reddit connection readiness

1. Before commercial use, get written authorization covering BT38's specific use under [Reddit's Responsible Builder Policy](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy). Confirm whether the managed connector's authorization covers the use. Connecting a Reddit account does not grant commercial use rights.
2. Once covered, authorize the Reddit account in the BT38-owned Composio project via its managed OAuth screen. Do not use Reddit passwords, cookies or tokens in chat or GitHub. Do not grant more permissions than the owner approves.
3. Run `python3 engine/reddit_connection_check.py` locally with `BT38_REDDIT_USE_AUTHORIZED=1`, `BT38_REDDIT_CONNECTION_ID`, and `COMPOSIO_API_KEY` supplied securely at runtime. Record the approval separately. Use a dedicated project key, never a committed secret.
4. The check queries only one connection's metadata. It does not search threads, access DMs, or post, and does not prove the Reddit API actions or live discovery. GitHub Actions only tests fixtures. Turn on neither polling nor publication until a separate approved live test succeeds.

No account is configured by this branch. The importer only creates pending-review drafts. Exact human approval remains mandatory for every outbound action.
