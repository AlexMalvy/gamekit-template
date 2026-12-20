import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("build_web", Path(__file__).parent.parent / "tools" / "build_web.py")
build_web = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build_web)


def test_stage_copies_every_game_file_and_gamekit(tmp_path):
    root = tmp_path / "game_repo"
    for name in ["main.py", "ref.py", "utils.py", "game/__init__.py", "levels/one.txt", "assets/a.png",
                 ".venv/x", "build/old", "tests/test_x.py", "tools/build_web.py", ".git/HEAD", "README.md"]:
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("x")
    staging = tmp_path / "staging"

    build_web.stage(root, staging)

    staged = {path.name for path in staging.iterdir()}
    assert {"main.py", "ref.py", "utils.py", "game", "levels", "assets", "gamekit"} <= staged
    assert not staged & {".venv", "build", "tests", "tools", ".git", "README.md"}


def test_default_command_builds_and_serves(tmp_path):
    command = build_web.pygbag_command([], tmp_path)
    assert command[-1] == str(tmp_path)
    assert "--build" not in command and "--archive" not in command


def test_build_only_and_archive_flags(tmp_path):
    assert "--build" in build_web.pygbag_command(["--build-only"], tmp_path)
    assert "--archive" in build_web.pygbag_command(["--archive"], tmp_path)
