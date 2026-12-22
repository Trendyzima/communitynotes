import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")

class TestagramCommunityNotesBoundaryTests(unittest.TestCase):
    def test_main_owns_product_state(self):
        self.assertIn("Main owns the actual Testagram notes product", README)
        self.assertIn("Main owns contributor identity", README)
        self.assertIn("Main owns", README)
        self.assertIn("moderation", README.lower())

    def test_notes_are_research_and_evaluation_only(self):
        self.assertIn("not a separate notes backend", README)
        self.assertIn("offline evaluation", README)
        self.assertIn("Main owns", README)

    def test_video_ingestion_is_not_a_notes_dependency(self):
        self.assertIn("optional bounded worker", README.lower())
        self.assertIn("Blogger remains the canonical binary host", README)

    def test_license_and_asset_reuse_boundary(self):
        self.assertIn("Apache-2.0", README)
        self.assertIn("THIRD_PARTY_LICENSES", README)
        self.assertIn("before reusing implementation or assets", README)

if __name__ == "__main__":
    unittest.main()
