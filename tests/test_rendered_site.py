from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "_site"


class RenderedSiteSmokeTest(unittest.TestCase):
    def test_foundation_outputs_exist(self):
        required = [
            SITE / "index.html",
            SITE / "robots.txt",
            SITE / "figs" / "fifty-four.png",
        ]
        missing = [str(path.relative_to(ROOT)) for path in required if not path.is_file()]
        self.assertEqual(missing, [])

    def test_homepage_keeps_approved_copy(self):
        html = (SITE / "index.html").read_text(encoding="utf-8")
        self.assertIn('data-anchor-id="work">Work</h2>', html)
        self.assertIn("fifty-four.png", html)
        self.assertRegex(html, r'class="home-name">\s*Jeremie Spagnolo\s*</h1>')
        for label in ("Tennis tracking", "WTA rankings", "NHL pick probability",
                      "Goalie performance", "Film recommendations"):
            self.assertIn(label, html)
        self.assertNotIn("Earlier work", html)
        self.assertNotIn("Recent writing", html)
        self.assertNotIn('id="listing-recent-writing"', html)
        self.assertNotIn("Post-regulation", html)
        self.assertNotIn("Goalie Consistency", html)
        self.assertNotIn('class="home-about"', html)
        self.assertNotIn("quarto-color-scheme-toggle", html)

    def test_archive_keeps_earlier_notes(self):
        html = (SITE / "archive" / "index.html").read_text(encoding="utf-8")
        self.assertIn("Post-regulation", html)
        self.assertIn("Goalie Consistency", html)

    def test_original_feed_uses_same_articles(self):
        import xml.etree.ElementTree as ET
        feed = ET.parse(SITE / "index.xml")
        items = {item.findtext("title") for item in feed.findall(".//item")}
        self.assertIn("WTA Rankings", items)
        self.assertIn("NHL Pick Probability", items)
        self.assertIn("Goalie Performance", items)
        self.assertIn("Extracting Structured Data from Tennis Broadcasts", items)

    def test_discovery_outputs_exist(self):
        required = [
            SITE / "index.xml",
            SITE / "sitemap.xml",
            SITE / "404.html",
            SITE / "research" / "index.html",
            SITE / "archive" / "index.html",
        ]
        missing = [str(path.relative_to(ROOT)) for path in required if not path.is_file()]
        self.assertEqual(missing, [])

    def test_statistical_subjects_are_not_a_public_surface(self):
        homepage = (SITE / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("Statistical subjects", homepage)
        self.assertNotIn('href="./subjects/"', homepage)
        self.assertFalse((SITE / "subjects" / "index.html").exists())

    def test_homepage_image_has_no_redundant_visible_caption(self):
        homepage = (SITE / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("A warm, grainy overhead image", homepage)

    def test_homepage_open_graph_title_is_meaningful(self):
        html = (SITE / "index.html").read_text(encoding="utf-8")
        self.assertIn('property="og:title" content="Home – jeremie.spagnolo"', html)

    def test_pick_probability_and_video_fallback_contracts(self):
        canonical = (SITE / "research" / "nhl-pick-probability" / "index.html").read_text(
            encoding="utf-8"
        )
        self.assertIn('class="article-table"', canonical)
        self.assertIn('class="model-field-sheet"', canonical)
        self.assertIn('href="#applications"', canonical)
        self.assertIn("Montreal: prospect uncertainty", canonical)
        self.assertNotIn("Show historical code", canonical)
        video_page = (SITE / "2022" / "09" / "16" / "tennis-liveblog.html").read_text(
            encoding="utf-8"
        )
        self.assertIn("Your browser does not support this video", video_page)
        self.assertIn('href="../../../figs/player-detect-demo.mp4"', video_page)


if __name__ == "__main__":
    unittest.main()
