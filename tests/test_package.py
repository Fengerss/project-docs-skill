import json
import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(([^\s)]+)\)")
MARKDOWN_HEADING = re.compile(r"^[ \t]{0,3}(?:>[ \t]*)*#{1,6}[ \t]+(.+?)[ \t]*#*[ \t]*$", re.MULTILINE)


def github_heading_anchors(content):
    anchors = set()
    occurrences = {}
    for heading in MARKDOWN_HEADING.findall(content):
        slug = re.sub(r"[*_`~]", "", heading).lower()
        slug = re.sub(r"[^\w\- ]", "", slug, flags=re.UNICODE)
        slug = re.sub(r"\s+", "-", slug.strip())
        occurrence = occurrences.get(slug, 0)
        occurrences[slug] = occurrence + 1
        anchors.add(f"{slug}-{occurrence}" if occurrence else slug)
    return anchors


class PluginPackageTests(unittest.TestCase):
    def test_codex_and_claude_versions_match(self):
        codex = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
        claude = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(codex["version"], claude["version"])

    def test_packaged_skills_and_icons_exist(self):
        codex = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
        claude = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(
            {path.parent.name for path in (ROOT / "skills").glob("*/SKILL.md")},
            {"project-docs", "project-docs-human", "project-docs-agent"},
        )
        self.assertTrue((ROOT / claude["icon"].removeprefix("./")).is_file())
        self.assertTrue((ROOT / "assets" / "icon.png").is_file())
        self.assertEqual(codex["license"], claude["license"])

    def test_local_markdown_link_targets_exist(self):
        documents = [ROOT / "README.md"]
        for directory in (ROOT / "docs", ROOT / "skills", ROOT / "tests" / "fixtures"):
            documents.extend(directory.rglob("*.md"))
        for document in documents:
            content = document.read_text(encoding="utf-8")
            for target in MARKDOWN_LINK.findall(content):
                link = urlsplit(target)
                if link.scheme or link.netloc or not link.path:
                    continue
                with self.subTest(document=document.relative_to(ROOT), target=target):
                    self.assertTrue((document.parent / unquote(link.path)).exists())

    def test_local_markdown_section_links_resolve(self):
        documents = [ROOT / "README.md"]
        for directory in (ROOT / "docs", ROOT / "skills", ROOT / "tests" / "fixtures"):
            documents.extend(directory.rglob("*.md"))
        for document in documents:
            content = document.read_text(encoding="utf-8")
            for target in MARKDOWN_LINK.findall(content):
                link = urlsplit(target)
                if link.scheme or link.netloc or not link.fragment:
                    continue
                target_document = document.parent / unquote(link.path) if link.path else document
                if not target_document.is_file() or target_document.suffix.lower() != ".md":
                    continue
                anchors = github_heading_anchors(target_document.read_text(encoding="utf-8"))
                with self.subTest(document=document.relative_to(ROOT), target=target):
                    self.assertIn(unquote(link.fragment), anchors)


if __name__ == "__main__":
    unittest.main()
