"""Web build with pygbag.

pygbag can't install gamekit from GitHub, so this copies the game (every root entry except
development files, see EXCLUDED) and the installed gamekit package into build/web_src/, and
builds from there. The game's own folder stays clean.

    uv run python tools/build_web.py               # build and serve: open http://localhost:8000
    uv run python tools/build_web.py --archive     # build build/web_src/build/web.zip to upload to itch.io
    uv run python tools/build_web.py --build-only  # build into build/web_src/build/web/ without serving

The built page only works when served over HTTP (it downloads the game next to index.html),
so opening build/web_src/build/web/index.html straight from disk shows pygbag's debug console.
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
            "build", "dist", "tests", "tools", "pyproject.toml", "uv.lock",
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
        sys.exit("gamekit is not installed: run `uv sync` first")
    copy(gamekit, staging / "gamekit")

    for name in WEB_EXTRAS:
        extra = package_dir(name)
        if extra is not None:
            copy(extra, staging / name)


def pygbag_command(args: list[str], staging: Path = STAGING) -> list[str]:
    """pygbag serves the build on http://localhost:8000 unless told to only build or archive."""
    command = [sys.executable, "-m", "pygbag"]
    if "--archive" in args:
        command.append("--archive")
    elif "--build-only" in args:
        command.append("--build")
    return [*command, str(staging)]


def main() -> None:
    stage()
    args = sys.argv[1:]
    if "--archive" not in args and "--build-only" not in args:
        print("Serving the web build: open http://localhost:8000 (Ctrl+C to stop)")
    subprocess.run(pygbag_command(args), check=True)
    print(f"Web build in {STAGING / 'build' / 'web'}")


if __name__ == "__main__":
    main()
