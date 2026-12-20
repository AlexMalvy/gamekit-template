from typing import TYPE_CHECKING

import gamekit

if TYPE_CHECKING:
    import pygame


class Ref(gamekit.Core):
    """Shared game state. Engine fields (screen, inputs, deltatime, manager...) come from gamekit.Core.

    Add your game's own fields here, for example `player: "Player" = None`.
    """

    player: "pygame.FRect" = None
