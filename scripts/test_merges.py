"""Offline checks for the profile refresh workflow."""

import unittest
from unittest.mock import patch
from xml.etree import ElementTree

import render_merges as bot


def response(numbers):
    return {
        "total_count": len(numbers),
        "incomplete_results": False,
        "items": [
            {
                "repository_url": "https://api.github.com/repos/apache/beam",
                "number": n,
                "user": {"login": "PCTEJA"},
                "pull_request": {"merged_at": "2026-12-14T00:00:00Z"},
            }
            for n in numbers
        ],
    }


class TestRefresh(unittest.TestCase):
    def test_pytorch_landing(self):
        merges = {}
        bot.include_landings("other", merges)
        self.assertFalse(merges)
        bot.include_landings("PCTEJA", merges)
        self.assertEqual(list(merges), [bot.PYTORCH_PR])
        merges[bot.PYTORCH_PR] = "native"
        bot.include_landings("pcteja", merges)
        self.assertEqual(merges, {bot.PYTORCH_PR: "native"})

    def test_pages_and_incomplete_results(self):
        with patch.object(
            bot,
            "search",
            side_effect=[
                dict(response(range(1, 101)), total_count=101),
                dict(response([101]), total_count=101),
            ],
        ):
            self.assertEqual(len(bot.public_merges("PCTEJA")), 101)
        for data in [
            dict(response([1]), incomplete_results=True),
            response([]),
            response([1, 1]),
            dict(response([1]), total_count=4),
        ]:
            with (
                patch.object(bot, "search", return_value=data),
                self.assertRaises(ValueError),
            ):
                bot.public_merges("PCTEJA")

    def test_render(self):
        text = (
            "Hello\n<!-- skyline:start -->\n<!-- skyline:end -->\n### Building\n"
            "My hand-written content\n<!-- merges:start -->\n<!-- merges:end -->\nBye"
        )
        merges = {}
        for n, name in enumerate(
            ["apache/beam", "apache/beam", "example/demo"], start=1
        ):
            merges[name, n] = f"2026-01-0{n}T00:00:00Z"
            updated = bot.profile_text(text, "PCTEJA", merges)
            self.assertIn(f"{n} merged pull requests", updated)
            self.assertIn("### Building\nMy hand-written content", updated)
            self.assertIn(f"Latest merge [**{name} #{n}**]", updated)
            self.assertEqual(updated, bot.profile_text(updated, "PCTEJA", merges))
            text = updated
            counts = bot.Counter(repo for repo, _ in merges)
            self.assertIn('src="profile/open-source-skyline.svg"', updated)
            svg = bot.skyline(counts, name, n)
            ElementTree.fromstring(svg)
            self.assertEqual(svg.count('class="floor"'), n)
            self.assertEqual(svg.count('class="building"'), len(counts))
            self.assertIn(f"{name}  #{n}", svg)
        with self.assertRaises(ValueError):
            bot.profile_text("No markers", "PCTEJA", merges)

    def test_large_index(self):
        data = {f"org/repo-{i}": i + 1 for i in range(36)}
        svg = bot.skyline(data, "org/repo-35", 99)
        ElementTree.fromstring(svg)
        self.assertEqual(svg.count('class="building"'), 36)
        self.assertEqual(svg.count('class="floor"'), sum(data.values()))

    def test_districts_and_exclusions(self):
        repos = [
            "microsoft/debugpy",
            "googleapis/google-cloud-python",
            "google-labs-code/stitch-skills",
            "NVIDIA/AutoFA",
            "apache/airflow",
            "example/Cordon",
            "example/spiderman_extension",
            "example/spiderman-water-reminder-extension",
        ]
        data = response(range(1, len(repos) + 1))
        for pr, repo in zip(data["items"], repos):
            pr["repository_url"] = "https://api.github.com/repos/" + repo
        with patch.object(bot, "search", return_value=data):
            merges = bot.public_merges("PCTEJA")
        self.assertEqual([repo for repo, _ in merges], repos[:5])
        counts = bot.Counter(repo for repo, _ in merges)
        svg = bot.skyline(counts, repos[3], 4)
        self.assertEqual(svg.count('class="brand"'), 4)
        self.assertIn("prefers-color-scheme:dark", svg)
        self.assertIn("prefers-reduced-motion", svg)
        self.assertEqual(
            svg, bot.skyline(dict(reversed(list(counts.items()))), repos[3], 4)
        )
