"""Portable structural checks for the distributable Agent Skills."""

import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".claude" / "skills"
TOPICS = {
    "system-basics",
    "design-qualities",
    "failure-modes",
    "safe-delivery",
    "scale-on-demand",
    "data-model-choice",
    "transactions-concurrency",
    "query-indexes",
    "storage-engines",
    "specialized-data-stores",
    "service-boundaries",
}


class SkillProviderTest(unittest.TestCase):
    def test_exact_topics_and_portable_metadata(self):
        self.assertEqual(
            {path.name for path in SKILLS.iterdir()},
            TOPICS | {"project-intake"},
        )
        for folder in SKILLS.iterdir():
            with self.subTest(skill=folder.name):
                self.assertEqual([p.name for p in folder.iterdir()], ["SKILL.md"])
                text = (folder / "SKILL.md").read_text(encoding="utf-8")
                self.assertTrue(text.startswith("---\n"))
                metadata = text.split("---\n", 2)[1]
                self.assertEqual(re.findall(r"^name: (.+)$", metadata, re.M), [folder.name])
                desc = re.findall(r"^description: (.+)$", metadata, re.M)
                self.assertEqual(len(desc), 1)
                self.assertLessEqual(len(desc[0]), 1024)
                self.assertIn("Use when", desc[0])
                self.assertRegex(text, r"https://[a-zA-Z0-9.-]+/")
                self.assertRegex(text.lower(), r"\b(test|verify|verification)\b")
                self.assertNotRegex(text.lower(), r"youtube|youtu\.be|video lesson|# lesson ")

    def test_docs_cover_all_skills(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        sources = (ROOT / "docs" / "source-map.md").read_text(encoding="utf-8")
        for name in TOPICS | {"project-intake"}:
            with self.subTest(name=name):
                self.assertIn(f".claude/skills/{name}/SKILL.md", readme)
                self.assertIn(f"`{name}`", sources)
        for document in (readme, sources):
            self.assertNotRegex(document.lower(), r"youtube|youtu\.be|timestamp|video chapters|# lesson ")

    def test_published_files_do_not_contain_local_settings_or_archives(self):
        tracked = subprocess.run(
            ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
            cwd=ROOT, capture_output=True, check=True,
        ).stdout.decode("utf-8").split("\0")
        for path in filter(None, tracked):
            with self.subTest(path=path):
                self.assertFalse(path.startswith(".claude/settings"))
                self.assertNotIn(Path(path).suffix.lower(), {".exe", ".pdf", ".zip", ".env"})
        self.assertEqual(len(list(SKILLS.glob("*/SKILL.md"))), 12)


if __name__ == "__main__":
    unittest.main()
