"""Web build with pygbag.

pygbag can't install gamekit from GitHub, so this copies the game and the installed gamekit
package into build/web_src/ and builds from there. The game's own folder stays clean.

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
GAME_FILES = ["main.py", "ref.py", "game", "assets"]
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


def stage() -> None:
    shutil.rmtree(STAGING, ignore_errors=True)
    STAGING.mkdir(parents=True)
    for name in GAME_FILES:
        copy(ROOT / name, STAGING / name)

    gamekit = package_dir("gamekit")
    if gamekit is None:
        sys.exit("gamekit is not installed: pip install -r requirements.txt")
    copy(gamekit, STAGING / "gamekit")

    for name in WEB_EXTRAS:
        extra = package_dir(name)
        if extra is not None:
            copy(extra, STAGING / name)


def main() -> None:
    stage()
    command = [sys.executable, "-m", "pygbag", "--build"]
    if "--archive" in sys.argv:
        command.append("--archive")
    subprocess.run([*command, str(STAGING)], check=True)
    print(f"Web build ready in {STAGING / 'build' / 'web'}")


if __name__ == "__main__":
    main()
