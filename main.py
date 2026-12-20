"""Entry point. pygbag (web builds) expects main.py at the root with a module-level asyncio.run."""
import asyncio

from gamekit import run_async

from game.config import CONFIG, setup

asyncio.run(run_async(CONFIG, setup))
