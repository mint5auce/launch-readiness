"""Validate the source tree, local links and worked examples without network access."""

import argparse
import hashlib
import io
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import yaml

from check_review import compare, read_register
from check_shareable import inspect

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = ROOT / "tests" / "projects"
EXAMPLES = ROOT / "examples"
# Do not collect files by glob. Local reviews and development assets stay out.
RUNTIME = (
    "LICENSE", "SKILL.md", "agents/openai.yaml", "references/checks.md",
    "references/review.md", "references/sharing.md", "references/sources.md",
    "scripts/check_review.py", "scripts/check_shareable.py", "scripts/check_sources.py",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(relative):
    return (ROOT / relative).read_text(encoding="utf-8")


def check_metadata():
    before, block, body = read("SKILL.md").split("---\n", 2)
    require(not before and body.strip(), "Expected frontmatter and instructions")
    metadata = yaml.safe_load(block)
    require(metadata["name"] == "launch-readiness", "Unexpected skill name")
    require(0 < len(metadata["description"].strip()) <= 1024, "Check skill description")
    version = metadata["metadata"]["version"]
    require(re.fullmatch(r"\d+\.\d+\.\d+", version), "Use a three-part version")
    require(f"**v{version}**" in read("README.md"), "README and skill versions differ")
    require(metadata["license"] == "MIT" and read("LICENSE").startswith("MIT License\n"),
            "Check licence declaration")
    ui = yaml.safe_load(read("agents/openai.yaml"))["interface"]
    require(ui["display_name"].strip() and 25 <= len(ui["short_description"]) <= 64,
            "Check skill picker metadata")
    require("$" + metadata["name"] in ui["default_prompt"], "Missing invocation")
    topics = re.findall(r"^### (\d\d) · ", read("references/checks.md"), re.M)
    require(topics == [f"{number:02d}" for number in range(1, 31)], "Check topic numbering")
    return version


def check_local_links():
    paths = list(ROOT.glob("*.md"))
    for name in ("references", "examples", "tests"):
        paths.extend((ROOT / name).rglob("*.md"))
    for path in paths:
        for target in re.findall(r"\]\(([^)\n]+)\)", path.read_text(encoding="utf-8")):
            url = urlsplit(target)
            if url.scheme == "https" or target.startswith("#"):
                continue
            local = (path.parent / unquote(url.path)).resolve()
            require(not url.scheme and not url.netloc and ROOT in local.parents
                    and local.is_file(), f"{path.name} has a broken or non-local link")
    return len(paths)


def check_examples():
    # These are structural checks. The behavioural rubric lives in tests/evaluate.md.
    cases = {
        "personal-site": ("full", [], []),
        "offline-cli": ("full", [], []),
        "stripe-saas": ("focused", ["20", "21", "22", "23", "24", "25"], []),
        "learning-app": ("focused", ["01", "07", "08", "09", "10", "11", "12", "14", "30"], []),
        "android-analytics": ("changes-only", [], ["build-40.md", "build-41.md"]),
    }
    for name, (mode, scope, earlier) in cases.items():
        directory = PROJECTS / name
        require((directory / "RELEASE.md").is_file(), f"Missing {name} evidence")
        baselines = [read_register(directory / p) for p in earlier]
        rows = read_register(EXAMPLES / f"{name}.md")
        errors, _ = compare(rows, baselines, mode=mode, scope=scope)
        require(not errors, f"{name}: {errors}")
    for name in ("stripe-saas", "learning-app"):
        summary = read(EXAMPLES / f"{name}.shareable.md")
        warnings = list(inspect(summary, ["Avery Example", "SUMAC-482", "AMBER-915"]))
        require(summary.strip() and not warnings, f"{name} check shared draft: {warnings}")


def package(version):
    """Build a clean archive in memory before creating a new local file."""
    data = io.BytesIO()
    with ZipFile(data, "w") as archive:
        for name in sorted(RUNTIME):
            path = ROOT / name
            require(path.is_file() and path.resolve() == path, f"Check runtime file {name}")
            info = ZipInfo(f"launch-readiness/{name}")
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes(), compress_type=ZIP_DEFLATED)
    with ZipFile(data) as archive:
        require(archive.testzip() is None, "Archive integrity check failed")
    target = ROOT / "dist" / f"launch-readiness-v{version}.zip"
    require(not target.parent.is_symlink(), "Use a local dist directory")
    target.parent.mkdir(exist_ok=True)
    with target.open("xb") as handle:
        handle.write(data.getvalue())
    print(f"{target.name} ({len(RUNTIME)} files) SHA-256 {hashlib.sha256(data.getvalue()).hexdigest()}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", action="store_true",
                        help="create a new installable ZIP in dist after validation")
    args = parser.parse_args()
    try:
        version = check_metadata()
        count = check_local_links()
        check_examples()
        if args.package:
            package(version)
    except (KeyError, TypeError, ValueError, OSError, yaml.YAMLError) as error:
        print(f"Validation failed: {error}", file=sys.stderr)
        return 1
    print(f"launch-readiness v{version}: metadata, 30 topics, local links in {count} documents,"
          " five registers and two shareable summaries passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
