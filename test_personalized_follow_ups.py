import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import personalized_follow_ups as m
class FollowTests(unittest.TestCase):
    def test_a_permitted_contact_gets_the_last_topic(self):
        draft = m.follow_up({"email": "a@b.co", "permitted": True}, [{"topic": "quote", "text": "Website quote"}])
        self.assertEqual(draft["to"], "a@b.co")
        self.assertIn("quote", draft["body"])

    def test_a_blocked_contact_is_not_drafted(self):
        with self.assertRaises(PermissionError):
            m.follow_up({"email": "a@b.co", "permitted": False}, [{"topic": "quote", "text": "Hi"}])

    def test_empty_history_is_rejected(self):
        with self.assertRaises(ValueError):
            m.follow_up({"email": "a@b.co", "permitted": True}, [])
