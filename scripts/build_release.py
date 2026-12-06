"""Build release ZIPs for platforms that install skills by upload.

Outputs (in dist/):
  claude-ai-skills.zip            Whole plugin for Claude.ai (Customize > Plugins >
                                  Add > Upload plugin). One top-level folder holding
                                  .claude-plugin/plugin.json, skills/, README, LICENSE.
  gemini-<skill-name>.zip         One per skill for gemini.google.com (Customize >
                                  Skills > Create > Upload). SKILL.md at the ZIP root,
                                  as Gemini requires; one skill per upload.

Usage: python scripts/build_release.py
"""
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
SKILLS = ROOT / "skills"
PLUGIN_FILES = [".claude-plugin/plugin.json", "README.md", "LICENSE"]


def add_tree(zf: zipfile.ZipFile, src: Path, arc_prefix: str) -> None:
    for path in sorted(src.rglob("*")):
        if path.is_file() and path.name != ".DS_Store" and "__pycache__" not in path.parts:
            zf.write(path, f"{arc_prefix}{path.relative_to(src).as_posix()}")


def main() -> None:
    DIST.mkdir(exist_ok=True)
    skill_dirs = sorted(p for p in SKILLS.iterdir() if (p / "SKILL.md").is_file())

    claude_zip = DIST / "claude-ai-skills.zip"
    with zipfile.ZipFile(claude_zip, "w", zipfile.ZIP_DEFLATED) as zf:
        for rel in PLUGIN_FILES:
            zf.write(ROOT / rel, f"garmin-skills/{rel}")
        add_tree(zf, SKILLS, "garmin-skills/skills/")
    print(f"built {claude_zip.relative_to(ROOT)}")

    for skill in skill_dirs:
        out = DIST / f"gemini-{skill.name}.zip"
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
            add_tree(zf, skill, "")
        print(f"built {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
