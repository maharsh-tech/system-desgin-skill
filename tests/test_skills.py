"""Portable structural checks for the distributable Agent Skills."""

import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".claude" / "skills"
LESSONS = {
    "system-basics": 147,
    "design-qualities": 222,
    "failure-modes": 351,
    "safe-delivery": 418,
    "scale-on-demand": 474,
    "data-model-choice": 557,
    "transactions-concurrency": 644,
    "query-indexes": 722,
    "storage-engines": 789,
    "specialized-data-stores": 877,
    "service-boundaries": 925,
}


class SkillProviderTest(unittest.TestCase):
    def test_exact_curriculum_and_portable_metadata(self):
        self.assertEqual(
            {path.name for path in SKILLS.iterdir()},
            set(LESSONS) | {"project-intake"},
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
                if folder.name in LESSONS:
                    self.assertIn(
                        f"https://www.youtube.com/watch?v=v3yiCJl77U8&t={LESSONS[folder.name]}s",
                        text,
                    )

    def test_docs_cover_all_skills(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        sources = (ROOT / "docs" / "source-map.md").read_text(encoding="utf-8")
        for name, timestamp in LESSONS.items():
            with self.subTest(name=name):
                self.assertIn(f".claude/skills/{name}/SKILL.md", readme)
                self.assertIn(f"`{name}`", sources)
                self.assertIn(f"t={timestamp}s", sources)
        self.assertIn(".claude/skills/project-intake/SKILL.md", readme)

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
