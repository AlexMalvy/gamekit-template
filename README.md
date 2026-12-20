# gamekit-template

A starting point for pygame-ce games built on [gamekit](https://github.com/AlexMalvy/gamekit): a main menu, a settings screen (fullscreen, controls, volumes, all saved) and a placeholder game scene, plus desktop and web builds.

## Start a new game

1. On GitHub, click **Use this template → Create a new repository**, then clone it.
2. Create a virtual environment and install:

   ```bash
   python -m venv .venv
   .venv/Scripts/activate            # Windows (macOS/Linux: source .venv/bin/activate)
   pip install -r requirements.txt -r requirements-dev.txt
   ```

3. In `game/config.py`, set `title` and `app_name`. `app_name` names the save folder: pick it once and keep it.
4. Run the game: `python main.py`

## Where things go

| Path | What |
|---|---|
| `main.py` | Entry point (keep it at the root: pygbag needs it there) |
| `ref.py` | `Ref`, the shared game state. Add your own fields, like `player` |
| `game/config.py` | Title, controls (actions), theme, and scene registration in `setup()` |
| `game/scenes/` | Your scenes |
| `assets/` | Fonts, images, sounds and music |

Inside scenes, read `Ref.screen`, `Ref.inputs.<action>`, `Ref.deltatime` and `Ref.manager` as usual.

## Build

- **Desktop:** `pyinstaller main.spec --noconfirm` creates `dist/game`.
- **Web:** `python tools/build_web.py` builds into `build/web_src/build/web/`. Add `--archive` to get the `.zip` for itch.io.
  The script copies your game (everything at the root except dev files like `tests/`, `tools/` and `.venv`) and the installed gamekit into `build/web_src/` first, because pygbag can't install packages from GitHub.

Web builds run on pygbag's Python 3.12, so don't use Python features newer than 3.12 in your game code if you ship to the web.

## Upgrade gamekit

gamekit is pinned to a release tag in `requirements.txt`. To upgrade:

1. Read the gamekit [changelog](https://github.com/AlexMalvy/gamekit/blob/main/CHANGELOG.md).
2. Change the tag (`@v0.1.0` → `@v0.2.0`) in a branch, then run `pip install -r requirements.txt`.
3. Play-test, and open a pull request.

Found a bug in gamekit, or need something from it during a jam? Work around it in your game (subclass or override), and open an issue or pull request on [gamekit](https://github.com/AlexMalvy/gamekit).

## Tests

`pytest` checks that the game starts and reaches the main menu, headless.
