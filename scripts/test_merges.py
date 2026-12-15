"""Offline checks for the profile refresh workflow."""
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

import render_merges as bot


def response(numbers):
    return {
        'total_count': len(numbers), 'incomplete_results': False,
        'items': [{'repository_url': 'https://api.github.com/repos/apache/beam',
                   'number': n, 'user': {'login': 'PCTEJA'},
                   'pull_request': {'merged_at': '2026-12-14T00:00:00Z'}} for n in numbers],
    }


class TestRefresh(unittest.TestCase):
    def test_pages_and_incomplete_results(self):
        with patch.object(bot, 'search', side_effect=[
                dict(response(range(1, 101)), total_count=101),
                dict(response([101]), total_count=101)]):
            self.assertEqual(len(bot.public_merges('PCTEJA')), 101)
        for data in [dict(response([1]), incomplete_results=True), response([]),
                     response([1, 1]), dict(response([1]), total_count=4)]:
            with patch.object(bot, 'search', return_value=data), self.assertRaises(ValueError):
                bot.public_merges('PCTEJA')

    def test_render(self):
        text = ('Hello\n<!-- skyline:start -->\n<!-- skyline:end -->\n### Building\n'
                'My hand-written content\n<!-- merges:start -->\n<!-- merges:end -->\nBye')
        merges = {}
        for n, name in enumerate(['apache/beam', 'apache/beam', 'example/demo'], start=1):
            merges[name, n] = f'2026-01-0{n}T00:00:00Z'
            updated = bot.profile_text(text, 'PCTEJA', merges)
            self.assertIn(f'{n} merged pull requests', updated)
            self.assertIn('### Building\nMy hand-written content', updated)
            self.assertIn(f'Latest merge [**{name} #{n}**]', updated)
            self.assertEqual(updated, bot.profile_text(updated, 'PCTEJA', merges))
            text = updated
            counts = bot.Counter(repo for repo, _ in merges)
            for dark in (True, False):
                svg = bot.skyline(counts, dark, name, n)
                ElementTree.fromstring(svg)
                self.assertEqual(svg.count('href="#floor'), n)
                self.assertEqual(svg.count('href="#roof'), len(counts))
                self.assertIn(f'Latest merge · #{n}', svg)
        with self.assertRaises(ValueError):
            bot.profile_text('No markers', 'PCTEJA', merges)

    def test_large_index(self):
        data = {f'org/repo-{i}': i+1 for i in range(36)}
        svg = bot.skyline(data, False, 'org/repo-35', 99)
        ElementTree.fromstring(svg)
        self.assertEqual(svg.count('href="#roof'), 36)
        self.assertEqual(svg.count('href="#floor'), sum(data.values()))
