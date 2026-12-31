import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

import hostel_mess_feedback_analyzer as analyzer


class TestValidation(unittest.TestCase):
    def test_validate_date_accepts_iso(self):
        self.assertEqual(analyzer.validate_date("2026-11-27"), date(2026, 11, 27))

    def test_validate_date_rejects_invalid(self):
        with self.assertRaises(ValueError):
            analyzer.validate_date("27-11-2026")
        with self.assertRaises(ValueError):
            analyzer.validate_date("2026-02-30")

    def test_validate_rating(self):
        self.assertEqual(analyzer.validate_rating("1"), 1)
        self.assertEqual(analyzer.validate_rating(5), 5)
        for bad in ("0", "6", "3.5", "abc", None):
            with self.assertRaises(ValueError):
                analyzer.validate_rating(bad)

    def test_validate_meal(self):
        self.assertEqual(analyzer.validate_meal("breakfast"), "Breakfast")
        self.assertEqual(analyzer.validate_meal("  LUNCH "), "Lunch")
        self.assertEqual(analyzer.validate_meal("Dinner"), "Dinner")
        with self.assertRaises(ValueError):
            analyzer.validate_meal("Midnight Snack")


class TestAnalytics(unittest.TestCase):
    def test_dish_statistics_case_insensitive_and_skips_bad_rows(self):
        rows = [
            {"dish": "Paneer Rice", "rating": "4"},
            {"dish": "paneer rice", "rating": "2"},
            {"dish": "Dal", "rating": "bad"},
            {"dish": "", "rating": "5"},
        ]
        stats = analyzer.dish_statistics(rows)
        self.assertEqual(stats, {"Paneer Rice": (3.0, 2)})

    def test_rank_dishes_tie_breaker(self):
        stats = {
            "Poha": (4.0, 1),
            "Dal": (4.0, 2),
            "Aloo Paratha": (4.0, 2),
            "Mix Veg": (2.0, 3),
        }
        ordered = [name for name, _ in analyzer.rank_dishes(stats)]
        self.assertEqual(ordered, ["Aloo Paratha", "Dal", "Poha", "Mix Veg"])

    def test_count_complaint_words_whole_word_only(self):
        comments = [
            "Very cold and oily food!",
            "The bread was stale.",
            "Colder weather, not spoiled",
        ]
        counts = analyzer.count_complaint_words(comments)
        self.assertEqual(counts["cold"], 1)
        self.assertEqual(counts["oily"], 1)
        self.assertEqual(counts["stale"], 1)

    def test_weekly_records_window(self):
        today = date(2026, 12, 31)
        rows = [
            {"date": "2026-12-24", "rating": "3"},  # outside (7 days ago)
            {"date": "2026-12-25", "rating": "4"},  # inside (6 days ago)
            {"date": "2026-12-31", "rating": "5"},  # inside (today)
            {"date": "2027-01-01", "rating": "5"},  # future
            {"date": "invalid", "rating": "2"},
        ]
        selected = analyzer.weekly_records(rows, today=today)
        self.assertEqual([r["date"] for r in selected], ["2026-12-25", "2026-12-31"])


class TestStorageAndCLI(unittest.TestCase):
    def test_save_and_load_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            csv_path = Path(tmpdir) / "feedback.csv"
            with patch.object(analyzer, "DATA_FILE", csv_path):
                analyzer.save_feedback(
                    {
                        "date": "2026-12-31",
                        "meal": "Lunch",
                        "dish": "Rajma",
                        "rating": 5,
                        "comment": "Fresh and hot",
                    }
                )
                rows = analyzer.load_feedback()
                self.assertEqual(len(rows), 1)
                self.assertEqual(rows[0]["dish"], "Rajma")
                self.assertEqual(rows[0]["rating"], "5")

    def test_parse_args_csv_override(self):
        args = analyzer.parse_args(["--csv", "feedback_sample.csv"])
        self.assertEqual(args.csv, Path("feedback_sample.csv"))


if __name__ == "__main__":
    unittest.main()
