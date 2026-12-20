import asyncio
import os

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

from gamekit import Core, run_async, save  # noqa: E402


def test_template_boots_headless(tmp_path, monkeypatch):
    monkeypatch.setattr(save, "save_path", lambda name: tmp_path / name)
    from game.config import CONFIG, setup

    asyncio.run(run_async(CONFIG, setup, max_frames=5))
    assert Core.manager.current_name == "main_menu"
