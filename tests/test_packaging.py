import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read_json(relative_path: str) -> dict:
    with (ROOT / relative_path).open(encoding="utf-8") as handle:
        return json.load(handle)


class ClaudePackagingTests(unittest.TestCase):
    def test_claude_manifest_references_existing_skill(self) -> None:
        manifest = read_json(".claude-plugin/plugin.json")

        self.assertEqual(manifest["name"], "andrej-karpathy-skills")
        self.assertEqual(manifest["skills"], ["./skills/karpathy-guidelines"])
        self.assertTrue((ROOT / "skills/karpathy-guidelines/SKILL.md").exists())

    def test_claude_marketplace_lists_plugin(self) -> None:
        marketplace = read_json(".claude-plugin/marketplace.json")
        plugin_names = [plugin["name"] for plugin in marketplace["plugins"]]

        self.assertIn("andrej-karpathy-skills", plugin_names)

    def test_skill_frontmatter_is_present(self) -> None:
        skill_text = (ROOT / "skills/karpathy-guidelines/SKILL.md").read_text(
            encoding="utf-8"
        )

        self.assertIn("name: karpathy-guidelines", skill_text)
        self.assertIn("description:", skill_text)


class CodexPackagingTests(unittest.TestCase):
    def test_codex_manifest_exists(self) -> None:
        manifest = read_json(".codex-plugin/plugin.json")

        self.assertEqual(manifest["name"], "andrej-karpathy-skills")
        self.assertEqual(manifest["skills"], "./skills/")
        self.assertIn("codex", manifest["keywords"])
        self.assertEqual(manifest["interface"]["category"], "Coding")

    def test_codex_guidance_file_exists(self) -> None:
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")

        self.assertIn("Think Before Coding", agents)
        self.assertIn("Simplicity First", agents)
        self.assertIn("Goal-Driven Execution", agents)

    def test_readme_mentions_codex_installation(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")

        self.assertIn("Codex", readme)
        self.assertIn("~/.codex/skills", readme)
        self.assertIn("AGENTS.md", readme)


if __name__ == "__main__":
    unittest.main()
