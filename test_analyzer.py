"""Unit tests for analyzer (no network needed). Run: python -m unittest -v"""

import unittest

import analyzer

SAMPLE_USER = {
    "login": "adarshkummarfr",
    "name": "Adarsh Kumar",
    "bio": "Aspiring developer",
    "public_repos": 3,
    "followers": 1,
    "following": 1,
    "html_url": "https://github.com/adarshkummarfr",
}

SAMPLE_REPOS = [
    {"name": "study-focus-timer", "language": "JavaScript", "fork": False,
     "stargazers_count": 5, "forks_count": 1, "description": "Pomodoro app",
     "html_url": "https://github.com/adarshkummarfr/study-focus-timer"},
    {"name": "expense-tracker-cli", "language": "Python", "fork": False,
     "stargazers_count": 3, "forks_count": 0, "description": "CLI tracker",
     "html_url": "https://github.com/adarshkummarfr/expense-tracker-cli"},
    {"name": "some-fork", "language": "Python", "fork": True,
     "stargazers_count": 100, "forks_count": 50, "description": None,
     "html_url": "https://github.com/adarshkummarfr/some-fork"},
]


class TestAnalyzer(unittest.TestCase):
    def test_language_breakdown(self):
        breakdown = analyzer.language_breakdown(SAMPLE_REPOS)
        self.assertEqual(breakdown[0], ("Python", 2, 66.7))
        self.assertEqual(breakdown[1], ("JavaScript", 1, 33.3))

    def test_language_breakdown_empty(self):
        self.assertEqual(analyzer.language_breakdown([]), [])

    def test_top_repositories_excludes_forks(self):
        top = analyzer.top_repositories(SAMPLE_REPOS)
        self.assertEqual([r["name"] for r in top],
                         ["study-focus-timer", "expense-tracker-cli"])

    def test_profile_stats(self):
        stats = analyzer.profile_stats(SAMPLE_USER, SAMPLE_REPOS)
        self.assertEqual(stats["total_stars"], 108)
        self.assertEqual(stats["original_repos"], 2)
        self.assertEqual(stats["forked_repos"], 1)

    def test_render_markdown_contains_key_sections(self):
        report = analyzer.render_markdown(SAMPLE_USER, SAMPLE_REPOS)
        self.assertIn("Adarsh Kumar", report)
        self.assertIn("## 💻 Languages", report)
        self.assertIn("study-focus-timer", report)


if __name__ == "__main__":
    unittest.main()
