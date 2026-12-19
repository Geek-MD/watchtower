from pathlib import Path
import runpy
import unittest

image_tags = runpy.run_path(str(Path(__file__).with_name("docker-tags.py")))["image_tags"]


class DockerTagsTest(unittest.TestCase):
    def release(self, **changes):
        release = {"tag_name": "v1.7.4", "prerelease": True, "draft": False}
        release.update(changes)
        return {"action": "published", "release": release}

    def test_prerelease_does_not_update_latest(self):
        self.assertEqual(image_tags("release", self.release(), "v1.7.4"), ["edisonmontes/watchtower:1.7.4"])

    def test_stable_release_updates_latest(self):
        self.assertEqual(image_tags("release", self.release(prerelease=False), "v1.7.4"),
                         ["edisonmontes/watchtower:1.7.4", "edisonmontes/watchtower:latest"])

    def test_manual_build_only_updates_dev(self):
        self.assertEqual(image_tags("workflow_dispatch", {}, "v1.7.4"), ["edisonmontes/watchtower:dev"])

    def test_pr_has_its_own_validation_tag(self):
        self.assertEqual(image_tags("pull_request", {"number": 4}, "v1.7.4"), ["edisonmontes/watchtower:pr-4"])

    def test_rejects_mismatched_tag_or_draft(self):
        for changes in [{"tag_name": "v1.7.3"}, {"draft": True}]:
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                image_tags("release", self.release(**changes), "v1.7.4")

    def test_rejects_unsupported_event_or_action(self):
        for event, payload in [("push", {}), ("release", {"action": "created"})]:
            with self.subTest(event=event), self.assertRaises(ValueError):
                image_tags(event, payload, "v1.7.4")

    def test_rejects_invalid_version(self):
        with self.assertRaises(ValueError):
            image_tags("workflow_dispatch", {}, "invalid")
