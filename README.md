# gamekit-template

A starting point for pygame-ce games built on [gamekit](https://github.com/AlexMalvy/gamekit): a main menu, a settings screen (fullscreen, controls, volumes, all saved) and a placeholder game scene, plus desktop and web builds.

## Start a new game

You need [uv](https://docs.astral.sh/uv/) and git.

1. On GitHub, click **Use this template → Create a new repository**, then clone it.
2. Install everything (Python 3.14 from `.python-version`, the game's dependencies and the dev tools):

   ```bash
   uv sync
   ```

   Commit the `uv.lock` it creates, so the whole team installs exactly the same versions.
3. In `game/config.py`, set `title` and `app_name`. `app_name` names the save folder: pick it once and keep it. Also rename the project in `pyproject.toml`.
4. Run the game: `uv run python main.py`

## Where things go

| Path | What |
|---|---|
| `main.py` | Entry point (keep it at the root: pygbag needs it there) |
| `pyproject.toml` | Dependencies, including the pinned gamekit release |
| `ref.py` | `Ref`, the shared game state. Add your own fields, like `player` |
| `game/config.py` | Title, theme, and scene registration in `setup()` |
| `game/controls.py` | Your controls: one `Action` per attribute, shown in this order in the settings |
| `game/scenes/` | Your scenes |
| `assets/` | Fonts, images, sounds and music |

Inside scenes, read `Ref.screen`, `Ref.inputs.<action>`, `Ref.deltatime` and `Ref.manager` as usual.

## Build

- **Desktop:** `uv run pyinstaller main.spec --noconfirm` creates `dist/game` (`dist/game.exe` on Windows).
- **Web:** `uv run python tools/build_web.py` builds the game and serves it: open **http://localhost:8000** (add `#debug` to the address to see the Python console).
  - `--archive` builds `build/web_src/build/web.zip` to upload to itch.io.
  - `--build-only` builds without serving.
  - The built `index.html` doesn't work when opened straight from disk: it must be served over HTTP.

The script copies your game (everything at the root except dev files like `tests/`, `tools/` and `.venv`) and the installed gamekit into `build/web_src/` first, because pygbag can't install packages from GitHub.

Two rules for web builds:
- **Import every third-party package your game uses in `main.py`** (`pygame` already is). pygbag decides what to download by scanning only `main.py`'s imports; a package imported elsewhere is missing in the browser.
- **Stick to Python 3.12 features**, since web builds run on pygbag's Python 3.12.

## Upgrade gamekit

gamekit is pinned to a release tag in `pyproject.toml`. To upgrade:

1. Read the gamekit [changelog](https://github.com/AlexMalvy/gamekit/blob/main/CHANGELOG.md).
2. In a branch, change the tag (`@v0.1.1` → `@v0.2.0`) and run `uv sync`.
3. Play-test, then open a pull request with `pyproject.toml` and `uv.lock`.

Found a bug in gamekit, or need something from it during a jam? Work around it in your game (subclass or override), and open an issue or pull request on [gamekit](https://github.com/AlexMalvy/gamekit).

## Tests

`uv run pytest` checks that the game starts and reaches the main menu, headless, and that the web build stages the right files.
