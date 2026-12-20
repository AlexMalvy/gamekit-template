"""Web build with pygbag.

pygbag can't install gamekit from GitHub, so this copies the game (every root entry except
development files, see EXCLUDED) and the installed gamekit package into build/web_src/, and
builds from there. The game's own folder stays clean.

    python tools/build_web.py            # build, output in build/web_src/build/web/
    python tools/build_web.py --archive  # also make the .zip to upload to itch.io
"""
import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAGING = ROOT / "build" / "web_src"
# Everything at the repo root goes into the web build except these (development-only) entries
EXCLUDED = {".git", ".github", ".venv", "venv", ".idea", ".vscode", ".pytest_cache", "__pycache__",
            "build", "dist", "tests", "tools", "requirements.txt", "requirements-dev.txt",
            "main.spec", "pytest.ini", ".gitignore", ".python-version", "README.md", "LICENSE"}
# Pure-Python packages to bundle when the game uses them (pathfinding comes with gamekit[grid])
WEB_EXTRAS = ["pathfinding"]


def package_dir(name: str) -> Path | None:
    spec = importlib.util.find_spec(name)
    if spec is None or not spec.submodule_search_locations:
        return None
    return Path(next(iter(spec.submodule_search_locations)))


def copy(source: Path, target: Path) -> None:
    if source.is_dir():
        shutil.copytree(source, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    else:
        shutil.copy2(source, target)


def stage(root: Path = ROOT, staging: Path = STAGING) -> None:
    shutil.rmtree(staging, ignore_errors=True)
    staging.mkdir(parents=True)
    for entry in sorted(root.iterdir()):
        if entry.name not in EXCLUDED:
            copy(entry, staging / entry.name)

    gamekit = package_dir("gamekit")
    if gamekit is None:
        sys.exit("gamekit is not installed: pip install -r requirements.txt")
    copy(gamekit, staging / "gamekit")

    for name in WEB_EXTRAS:
        extra = package_dir(name)
        if extra is not None:
            copy(extra, staging / name)


def main() -> None:
    stage()
    command = [sys.executable, "-m", "pygbag", "--build"]
    if "--archive" in sys.argv:
        command.append("--archive")
    subprocess.run([*command, str(STAGING)], check=True)
    print(f"Web build ready in {STAGING / 'build' / 'web'}")


if __name__ == "__main__":
    main()
