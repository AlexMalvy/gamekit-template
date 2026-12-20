from pathlib import Path

from gamekit import AppConfig, Theme
from gamekit.ui.settings import SettingsScene

from ref import Ref
from game.controls import GameControls
from game.scenes.game_scene import GameScene
from game.scenes.main_menu import MainMenuScene

ASSETS_DIR = Path(__file__).parent.parent / "assets"


CONFIG = AppConfig(
    title="My Game",
    # Names the save folder (and browser storage); change it once, then keep it stable
    app_name="MyGame",
    controls=GameControls,
    first_scene="main_menu",
    resolution=(1920, 1080),
)


def setup():
    """Runs once the window exists: load assets, set the theme, register scenes."""
    # Load your fonts and sounds from ASSETS_DIR here, for example:
    #   from gamekit.assets import load_font, load_sound
    #   font = load_font(ASSETS_DIR / "fonts" / "my_font.ttf", 30)
    #   click = load_sound(ASSETS_DIR / "sounds" / "click.ogg", base_volume=0.5)
    #   Ref.theme = Theme(font=font, click_sound=click)
    Ref.theme = Theme()
    Ref.font = Ref.theme.font

    Ref.manager.register("main_menu", MainMenuScene())
    Ref.manager.register("game", GameScene())
    Ref.manager.register("settings", SettingsScene(fallback="main_menu"))
