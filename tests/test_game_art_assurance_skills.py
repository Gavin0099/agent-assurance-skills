"""Static packaging checks, not agent behavior or upstream execution."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_packages

CANDIDATES = {
    "hd2d-world-builder-assurance": (
        "8d5004738401c7059b8a307de8f759d4f049c888",
        ("skills/hd2d-world-builder/SKILL.md",),
    ),
    "nb3-pixel-craft-assurance": (
        "4735224b41d8a8e888bca3c7c32e063b5e872add",
        (
            "SKILL.md",
            "skills/nb3-pixel-scene-craft/SKILL.md",
            "skills/nb3-pixel-prop-craft/SKILL.md",
            "skills/nb3-pixel-paperdoll-craft/SKILL.md",
        ),
    ),
    "agent-sprite-forge-assurance": (
        "b04eff2879d7197150dc0cc62ced638d3f0ddeb8",
        (
            "skills/generate2dsprite/SKILL.md",
            "skills/video2dsprite/SKILL.md",
            "skills/generate2dmap/SKILL.md",
            "skills/generate2dmedia/SKILL.md",
            "skills/codeart2d/SKILL.md",
        ),
    ),
}
FILES = ("SKILL.md", "references/upstream.md", "assets/report.md")


class GameArtCandidateTests(unittest.TestCase):
    def test_all_candidates_are_self_contained_and_name_matches(self):
        for name in CANDIDATES:
            with self.subTest(name=name):
                actual = build_packages.skill_files(name, FILES)
                self.assertEqual(set(actual), set(FILES))
                root = build_packages.ROOT / "skills" / name
                self.assertEqual(
                    {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()},
                    set(FILES),
                )

    def test_all_ten_upstream_workflows_have_exact_pinned_links(self):
        for name, (pin, paths) in CANDIDATES.items():
            with self.subTest(name=name):
                reference = build_packages.repository_file(
                    f"skills/{name}/references/upstream.md"
                ).decode()
                for path in paths:
                    self.assertIn(f"/blob/{pin}/{path})", reference)
        self.assertEqual(sum(len(paths) for _, paths in CANDIDATES.values()), 10)

    def test_frozen_v010_community_allowlist_and_archives_exclude_candidates(self):
        self.assertEqual(set(build_packages.SKILLS), {
            "ai-pr-evidence-review", "agent-acceptance-test"
        })
        archives = build_packages.package_members()
        self.assertEqual(len(archives), 7)
        for name, members in archives.items():
            for candidate in CANDIDATES:
                self.assertFalse(any(candidate in member for member in members), name)

    def test_missing_candidate_reference_fails_closed(self):
        read = build_packages.repository_file
        name = "agent-sprite-forge-assurance"

        def missing(path):
            data = read(path)
            if path == f"skills/{name}/SKILL.md":
                return data + b"\n[bad reference](references/not-shipped.md)\n"
            return data

        with patch.object(build_packages, "repository_file", side_effect=missing):
            with self.assertRaisesRegex(ValueError, "unpackaged or external resource"):
                build_packages.skill_files(name, FILES)


if __name__ == "__main__":
    unittest.main()
