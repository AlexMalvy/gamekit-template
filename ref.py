from typing import TYPE_CHECKING

import gamekit

if TYPE_CHECKING:
    import pygame

    from game.controls import GameControls


class Ref(gamekit.Core):
    """Shared game state. Engine fields (screen, inputs, deltatime, manager...) come from gamekit.Core.

    Add your game's own fields here, for example `player: "Player" = None`.
    """

    # Type-only (no value): tells your editor which controls the game has, so it autocompletes
    # them and flags typos. Do the same for your asset container: `assets: "Assets"`.
    inputs: "GameControls"

    player: "pygame.FRect" = None
