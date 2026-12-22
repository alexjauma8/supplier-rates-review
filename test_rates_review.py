import io
import json
import unittest
from pathlib import Path
from unittest.mock import patch

import rates_review as rr


def sample(name):
    return Path("sample_emails", name).read_text(encoding="utf-8")


class RatesReviewTest(unittest.TestCase):
    def test_vat_already_included(self):
        self.assertEqual(rr.price_with_vat(rr.extract_with_rules(sample("01_boat_trip.txt"))), 320)

    def test_vat_is_added(self):
        self.assertEqual(rr.price_with_vat(rr.extract_with_rules(sample("02_cooking_class.txt"))), 184.5)

    def test_missing_information_is_reported(self):
        rate = rr.extract_with_rules(sample("03_wine_tour.txt"))
        self.assertEqual(rr.missing_fields(rate), ["vat", "cancellation"])
        self.assertIsNone(rr.price_with_vat(rate))

    def test_same_rate_is_saved_once(self):
        db = rr.open_database(":memory:")
        rate = rr.extract_with_rules(sample("01_boat_trip.txt"))
        rr.save(db, rate, "a")
        rr.save(db, rate, "b")
        self.assertEqual(db.execute("SELECT COUNT(*) FROM rates").fetchone()[0], 1)

    def test_claude_reply_is_read(self):
        """Uses a made-up reply, so it needs no API key."""
        text = '```json\n{"product": "Tour", "price": 100, "vat": 10}\n```'
        reply = io.BytesIO(json.dumps({"content": [{"type": "text", "text": text}]}).encode())
        with patch.dict("os.environ", {"ANTHROPIC_API_KEY": "test"}), \
             patch("urllib.request.urlopen", return_value=reply):
            rate = rr.extract_with_claude("any email")
        self.assertEqual(rr.price_with_vat(rate), 110)
        self.assertIn("cancellation", rr.missing_fields(rate))


if __name__ == "__main__":
    unittest.main()
