"""Check the shelf and index against the published issues."""
import sys
import unittest
from pathlib import Path

from bs4 import BeautifulSoup

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import build


class ArchiveTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.issues = [build.prepare(i) for i in build.load_issues() if not i.get('is_sample')]
        html = build.ENV.get_template('archive.html').render(
            page='archive', base='../', issues=cls.issues, title='往期')
        cls.archive = BeautifulSoup(html, 'html.parser')

    def test_spines_and_article_links_match_the_issues(self):
        volumes = self.archive.select('[data-volume]')
        self.assertEqual([v['data-volume'] for v in volumes], [i['id'] for i in self.issues])
        for volume, issue in zip(volumes, self.issues):
            url = f"../issues/{issue['id']}.html"
            self.assertEqual(volume.select_one('.book')['href'], url)
            section = self.archive.find(id=volume.select_one('.spine')['aria-controls'])
            self.assertEqual([a['href'] for a in section.select('.contents-entries a')],
                             [url + '#' + r['id'] for r in issue['records']])

    def test_cover_credit_and_brand(self):
        self.assertEqual(len(self.archive.select('.brand-mark')), 1)
        self.assertIsNotNone(self.archive.select_one('header .brand-mark'))
        for issue in self.issues:
            cover = issue['cover']
            if not cover.get('src'):
                continue
            with self.subTest(issue=issue['id']):
                volume = self.archive.find(attrs={'data-volume': issue['id']})
                self.assertTrue((build.ROOT / cover['src']).is_file())
                self.assertIn(cover['credit'], volume.select_one('.jacket-credit small').get_text())
                self.assertTrue(cover['source_url'])

    def test_issue_without_a_cover_uses_its_own_content(self):
        item = build.prepare(dict(id='example', date='2026-01-09', records=[
            dict(id='record', headline='遗址调查', period='商周', kind='调查简报')]))
        html = build.ENV.get_template('archive.html').render(
            page='archive', base='../', issues=[item], title='往期')
        page = BeautifulSoup(html, 'html.parser')
        self.assertEqual(page.select_one('.spine-topic').text, '商周')
        self.assertEqual(page.select_one('.jacket-title').text, '遗址调查')
        self.assertIsNone(page.select_one('.jacket-credit'))
