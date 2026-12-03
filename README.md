# Escoba del 15

## Project Description

Escoba del 15 is a desktop version of the traditional Spanish card game, built in Python with pygame. It uses the 40-card Spanish deck (oros, copas, espadas, bastos). On each turn, players try to capture cards from the table whose values add up to 15.

## Download

Get the build for your system from the [latest release](https://github.com/cis3296-f26/escoba-del-15/releases/latest). The builds aren't code-signed, so you approve the game once on first launch; the release page shows how.

## How to Play

You play against two CPU opponents. Everyone starts with 3 cards and 4 cards go face up on the table.

- **Card values:** cards 1–7 are worth their number; Sota (10) is 8, Caballo (11) is 9 and Rey (12) is 10.
- **Your turn:** play one card from your hand. Either **capture** table cards that add up to 15 together with your card, or **discard** it onto the table.
- **Escoba:** a capture that clears the whole table is an escoba, worth 1 point.
- When every hand is empty, everyone gets 3 more cards until the deck runs out. The last player to capture takes whatever is left on the table.

**Scoring each round** (a tie means nobody gets that point):

| | Points |
|---|---|
| Most cards captured | 1 |
| Most oros (coins) captured | 1 |
| Most sevens captured | 1 |
| The 7 of oros (Siete de Velo) | 1 |
| Each escoba | 1 |

The first player to reach **21 points** with a clear lead wins.

## Controls

| Action | Keyboard | Mouse |
|---|---|---|
| Move the cursor | W A S D or arrow keys | |
| Select or unselect a card | Space | Click the card |
| Capture | C | **Capture** button |
| Discard | X | **Discard** button |
| Clear your selection | Esc or N | Click selected cards again |
| Pause (Resume / Main menu / Quit) | Esc, with nothing selected | |
| How to play (from the menu) | H | **How to Play** button |
| Quit | Esc on the main menu or in the pause menu | Close the window |

To capture, select one card from your hand and the table cards to take with it. Keys can be changed in [`escoba/assets/config.ini`](escoba/assets/config.ini).

## Installation Instructions

To run from source, you need **Python 3.10+** and `pip`.

```bash
git clone https://github.com/cis3296-f26/escoba-del-15.git
cd escoba-del-15
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Build Instructions

You can run the game straight from source with no build step. To make a standalone executable with PyInstaller:

```bash
pyinstaller --windowed --name escoba --add-data "escoba/assets:escoba/assets" escoba/__main__.py
```

The build is written to `dist/`: `escoba.app` on macOS, an `escoba` folder on Windows and Linux.

## Run Instructions

From the project root, with the virtual environment active:

```bash
python -m escoba
```

A game window opens. To quit, close the window or press **Esc**.

To run the tests:

```bash
pytest
```

## Releasing

Push a version tag. The [Release workflow](.github/workflows/release.yml) tests, builds and publishes it:

```bash
git tag v0.1.0
git push origin v0.1.0
```

## Credits

Card art by [jcanabal, Spanish Deck - Pixel Art](https://jcanabal.itch.io/spanish-deck-pixel-art).
