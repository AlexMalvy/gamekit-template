import asyncio

from gamekit import Core, run_async, save


def test_template_controls_are_typed(tmp_path, monkeypatch):
    monkeypatch.setattr(save, "save_path", lambda name: tmp_path / name)
    from game.config import CONFIG, setup
    from game.controls import GameControls

    asyncio.run(run_async(CONFIG, setup, max_frames=1))
    assert isinstance(Core.inputs, GameControls)
    assert [action.name for action in Core.inputs.actions] == ["left", "right", "up", "down", "action"]
