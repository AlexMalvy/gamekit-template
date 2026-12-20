"""The game's controls: one Action per attribute, read as Ref.inputs.left, Ref.inputs.action...

The order here is the order of the Keybindings panel in the settings screen.
"""
import pygame

from gamekit import Action, Controls


class GameControls(Controls):
    left = Action("Left", {"azerty": pygame.K_q, "qwerty": pygame.K_a}, fixed=(pygame.K_LEFT,), mode="hold")
    right = Action("Right", {"azerty": pygame.K_d, "qwerty": pygame.K_d}, fixed=(pygame.K_RIGHT,), mode="hold")
    up = Action("Up", {"azerty": pygame.K_z, "qwerty": pygame.K_w}, fixed=(pygame.K_UP,), mode="hold")
    down = Action("Down", {"azerty": pygame.K_s, "qwerty": pygame.K_s}, fixed=(pygame.K_DOWN,), mode="hold")
    action = Action("Action", {"azerty": pygame.K_e, "qwerty": pygame.K_e})
