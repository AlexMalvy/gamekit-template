from gamekit import Scene
from gamekit.scaling import scaled_int
from gamekit.ui.layout import draw_title
from gamekit.ui.widgets import Button

from ref import Ref


class MainMenuScene(Scene):
    def __init__(self):
        self.buttons = [
            Button("Play", action=Ref.manager.switch, args=("game",)),
            Button("Settings", action=Ref.manager.switch, args=("settings",)),
            Button("Quit", action=Ref.manager.switch, args=("quit",)),
        ]
        top = Ref.screen.height // 2 - scaled_int(60)
        for index, button in enumerate(self.buttons):
            button.center_x()
            button.rect.y = top + index * (button.rect.height + scaled_int(Ref.theme.button_padding))

    def update(self):
        for button in self.buttons:
            button.update()
        if Ref.inputs.enter:
            Ref.manager.switch("game")

    def draw(self):
        Ref.screen.fill(Ref.theme.background_color)
        draw_title("My Game")
        for button in self.buttons:
            button.draw()
