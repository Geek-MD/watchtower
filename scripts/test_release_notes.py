"""Checks for the version guard used before creating a GitHub release."""

from pathlib import Path
import runpy
import tempfile
import unittest

release_notes = runpy.run_path(str(Path(__file__).with_name("release-notes.py")))["release_notes"]


class ReleaseNotesTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        (self.root / "internal/meta").mkdir(parents=True)
        (self.root / "VERSION").write_text("v1.2.3\n")
        (self.root / "internal/meta/meta.go").write_text('Version = "v1.2.3"\n')
        (self.root / "CHANGELOG.md").write_text(
            "# Changelog\n\n## [Unreleased]\n\nFuture changes\n\n"
            "## [1.2.3] - In development\n\n### Fixed\n\n- Current fix.\n\n"
            "## [1.2.2] - Base\n\n- Old fix.\n"
        )

    def test_extracts_only_the_requested_version(self):
        self.assertEqual(release_notes(self.root, "v1.2.3"), "### Fixed\n\n- Current fix.\n")

    def test_defaults_to_version_file(self):
        self.assertEqual(release_notes(self.root), release_notes(self.root, "v1.2.3"))

    def test_rejects_different_tag(self):
        with self.assertRaisesRegex(ValueError, "does not match"):
            release_notes(self.root, "v1.2.4")

    def test_rejects_different_code_version(self):
        (self.root / "internal/meta/meta.go").write_text('Version = "v1.2.4"\n')
        with self.assertRaisesRegex(ValueError, "meta.go must match"):
            release_notes(self.root)

    def test_rejects_invalid_version(self):
        (self.root / "VERSION").write_text("not-a-version")
        with self.assertRaisesRegex(ValueError, "format"):
            release_notes(self.root)

    def test_rejects_missing_or_duplicate_section(self):
        for changelog in ["## [1.2.2]\n- Old fix.\n", "## [1.2.3]\n- Fix.\n## [1.2.3]\n- Again.\n"]:
            with self.subTest(changelog=changelog):
                (self.root / "CHANGELOG.md").write_text(changelog)
                with self.assertRaisesRegex(ValueError, "exactly one"):
                    release_notes(self.root)

    def test_rejects_empty_notes(self):
        (self.root / "CHANGELOG.md").write_text("## [1.2.3]\n\n## [1.2.2]\n- Old fix.\n")
        with self.assertRaisesRegex(ValueError, "no release notes"):
            release_notes(self.root)


if __name__ == "__main__":
    unittest.main()
