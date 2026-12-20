from pathlib import Path

import pygame

from gamekit import Action, AppConfig, Theme
from gamekit.ui.settings import SettingsScene

from ref import Ref
from game.scenes.game_scene import GameScene
from game.scenes.main_menu import MainMenuScene

ASSETS_DIR = Path(__file__).parent.parent / "assets"

ACTIONS = [
    Action("left", "Left", {"azerty": pygame.K_q, "qwerty": pygame.K_a}, fixed=(pygame.K_LEFT,), mode="hold"),
    Action("right", "Right", {"azerty": pygame.K_d, "qwerty": pygame.K_d}, fixed=(pygame.K_RIGHT,), mode="hold"),
    Action("up", "Up", {"azerty": pygame.K_z, "qwerty": pygame.K_w}, fixed=(pygame.K_UP,), mode="hold"),
    Action("down", "Down", {"azerty": pygame.K_s, "qwerty": pygame.K_s}, fixed=(pygame.K_DOWN,), mode="hold"),
    Action("action", "Action", {"azerty": pygame.K_e, "qwerty": pygame.K_e}),
]

CONFIG = AppConfig(
    title="My Game",
    # Names the save folder (and browser storage); change it once, then keep it stable
    app_name="MyGame",
    actions=ACTIONS,
    first_scene="main_menu",
    resolution=(1920, 1080),
)


def setup():
    """Runs once the window exists: load assets, set the theme, register scenes."""
    # Load your fonts and sounds from ASSETS_DIR here, for example:
    #   font = gamekit.assets.load_font(ASSETS_DIR / "fonts" / "my_font.ttf", 30)
    #   click = gamekit.assets.load_sound(ASSETS_DIR / "sounds" / "click.ogg", base_volume=0.5)
    #   Ref.theme = Theme(font=font, click_sound=click)
    Ref.theme = Theme()
    Ref.font = Ref.theme.font

    Ref.manager.register("main_menu", MainMenuScene())
    Ref.manager.register("game", GameScene())
    Ref.manager.register("settings", SettingsScene(fallback="main_menu"))
