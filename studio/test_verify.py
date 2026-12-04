"""Regression cases for Markdown formatting and SVG disclosure placement."""
import unittest
from verify import ROOT, verify


class ProfileContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.readme = (ROOT / "README.md").read_text(encoding="utf8")

    def change_once(self, original, replacement):
        self.assertEqual(self.readme.count(original), 1, f"Update the regression fixture for {original!r}")
        return self.readme.replace(original, replacement, 1)

    def test_heading_whitespace_is_not_structure(self):
        verify(self.change_once("## Selected work", "##    Selected work"))

    def test_jump_in_heading_level(self):
        with self.assertRaisesRegex(SystemExit, "heading sequence"):
            verify(self.change_once("## Selected work", "#### Selected work"))

    def test_repeating_asset_outside_disclosure(self):
        start = self.readme.index("<details>")
        end = self.readme.index("</details>", start)
        exposed = self.readme[start:end].split("</summary>", 1)[1]
        with self.assertRaisesRegex(SystemExit, "repeats outside"):
            verify(self.readme[:start] + exposed + self.readme[end + len("</details>"):])

    def test_lost_deployment_evidence(self):
        with self.assertRaisesRegex(SystemExit, "missing evidence link"):
            verify(self.change_once("/pages.yml", "/unrelated.yml"))


if __name__ == "__main__":
    unittest.main()
