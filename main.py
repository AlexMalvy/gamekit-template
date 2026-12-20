"""Entry point. pygbag (web builds) expects main.py at the root with a module-level asyncio.run."""
import asyncio

# pygbag only downloads the packages that main.py itself imports. pygame-ce is used through
# gamekit, so import it here, along with any other third-party package your game needs
# (gamekit itself is copied into the build by tools/build_web.py).
import pygame  # noqa: F401

from gamekit import run_async

from game.config import CONFIG, setup

asyncio.run(run_async(CONFIG, setup))
