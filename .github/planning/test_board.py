import unittest
from unittest.mock import Mock, patch, MagicMock
import board


class Planning(unittest.TestCase):
    def setUp(self):
        self.env = dict(PLANNING_HOOK="https://discord.com/api/webhooks/" + "1"*18 + "/fixture",
                        PLANNING_MESSAGE="2"*18, GITHUB_EVENT_NAME="issues")
        self.issue = dict(html_url=board.LINK, body="**Lumenburrow Foundry | Game asset library**\n- [x] 01 Ready\n- [ ] 02 Next @everyone")
        self.send = Mock(side_effect=[self.issue, {"id": "2"*18}])

    def test_edit(self):
        board.sync(self.env, self.send)
        url, method, data = self.send.call_args.args
        self.assertEqual(method, "PATCH")
        self.assertTrue(url.endswith("/messages/" + "2"*18))
        self.assertEqual(data["allowed_mentions"], {"parse": []})
        self.assertEqual(data["embeds"][0]["description"], "[x] 01 Ready\n[ ] 02 Next @everyone")

    def test_init(self):
        self.env.update(MODE="initialize", GITHUB_EVENT_NAME="workflow_dispatch",
                        PLANNING_MESSAGE="", GITHUB_RUN_ATTEMPT="1")
        board.sync(self.env, self.send)
        self.assertEqual(self.send.call_args.args[1], "POST")
        self.assertTrue(self.send.call_args.args[0].endswith("?wait=true"))

    def test_guards(self):
        for change in [dict(PLANNING_MESSAGE=""), dict(PLANNING_HOOK="https://example.org"),
                       dict(MODE="initialize"), dict(MODE="initialize", GITHUB_EVENT_NAME="workflow_dispatch",
                                                    PLANNING_MESSAGE="", GITHUB_RUN_ATTEMPT="2")]:
            with self.assertRaises(SystemExit):
                board.sync(self.env | change, self.send)
        board.sync({"GITHUB_EVENT_NAME":"issues"}, self.send)
        self.send.assert_not_called()

    def test_missing_post_never_creates(self):
        self.send.side_effect = [self.issue, SystemExit("missing")]
        with self.assertRaises(SystemExit):
            board.sync(self.env, self.send)
        self.assertEqual(self.send.call_count, 2)
        self.assertEqual(self.send.call_args.args[1], "PATCH")

    def test_invalid_content(self):
        for body in ["", self.issue["body"] + "🌳"*2050]:
            with self.assertRaises(ValueError):
                board.render(self.issue | {"body":body})

    @patch.dict(board.os.environ, {"ROADMAP_READ_TOKEN": "fixture"})
    @patch("board.time.sleep")
    @patch("board.build_opener")
    def test_read_retry_and_isolation(self, build, sleep):
        response = MagicMock()
        response.__enter__.return_value.read.return_value = b'{}'
        send = build.return_value.open
        send.side_effect = [TimeoutError(), OSError(), response, OSError(), OSError()]
        self.assertEqual(board.request(board.ROADMAP), {})
        self.assertEqual(sleep.call_count, 2)
        self.assertEqual(send.call_args.args[0].get_header("Authorization"), "Bearer fixture")
        for method in ("PATCH", "POST"):
            with self.assertRaises(SystemExit):
                board.request("https://discord.com/fixture", method, {})
            self.assertFalse(send.call_args.args[0].has_header("Authorization"))
        self.assertEqual(send.call_count, 5)

    @patch("board.time.sleep")
    @patch("board.build_opener")
    def test_read_budget(self, build, sleep):
        build.return_value.open.side_effect = TimeoutError()
        with self.assertRaises(SystemExit):
            board.request(board.ROADMAP)
        self.assertEqual(build.return_value.open.call_count, 3)
        self.assertEqual(sleep.call_count, 2)
