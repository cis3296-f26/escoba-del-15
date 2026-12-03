# Escoba del 15

## Project Description

Escoba del 15 is a desktop version of the traditional Spanish card game, built in Python with pygame. It uses the 40-card Spanish deck (oros, copas, espadas, bastos). On each turn, players try to capture cards from the table whose values add up to 15.

## Download

Get the build for your system from the [latest release](https://github.com/cis3296-f26/escoba-del-15/releases/latest). The builds aren't code-signed, so you approve the game once on first launch; the release page shows how.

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
