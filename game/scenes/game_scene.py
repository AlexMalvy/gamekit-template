import pygame

from gamekit import Scene
from gamekit.scaling import scaled

from ref import Ref

SPEED = 500


class GameScene(Scene):
    """Placeholder: a square you move with the directional actions. Escape goes back to the menu."""

    def reset(self):
        size = scaled(60)
        Ref.player = pygame.FRect(0, 0, size, size)
        Ref.player.center = Ref.screen.get_rect().center

    def update(self):
        inputs = Ref.inputs
        step = scaled(SPEED) * Ref.deltatime
        Ref.player.x += (inputs.right - inputs.left) * step
        Ref.player.y += (inputs.down - inputs.up) * step
        Ref.player.clamp_ip(Ref.screen.get_rect())

        if inputs.escape:
            Ref.manager.switch("main_menu")

    def draw(self):
        Ref.screen.fill("midnightblue")
        pygame.draw.rect(Ref.screen, "gold", Ref.player)
