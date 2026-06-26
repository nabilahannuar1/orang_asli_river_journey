# Orang Asli River Journey

A 2D river-crossing puzzle game built with Python and Pygame, created for
**SWC3643 — Python Programming Language** (UPTM).

## Storyline

A Tok Batin (village elder) must guide his family safely across a flooded
jungle river on a small sampan. The sampan only carries the Elder and ONE
other passenger or item per trip. Left unsupervised, the mischievous Monkey
will eat the Durian — or scare off the timid Hornbill. Get everyone across
before the 120-second timer runs out!

## How to play

1. Click an entity on the riverbank to board the sampan.
2. Click **Cross River** (or press `SPACE`) to row across.
3. The Tok Batin always rows the boat — he travels on every trip.
4. Get all 5 entities to the right bank before the timer expires, without
   ever leaving a forbidden pair alone together.

**Rules:**
- Never leave the Monkey alone with the Durian.
- Never leave the Monkey alone with the Hornbill.
- The Child and Dog are safe with everyone.

**Controls:**
- `ESC` — Pause / Resume
- `R` — Restart
- Mouse — board/unboard entities, click buttons

## Project structure

```
orang_asli_river_journey/
├── main.py            # Game loop, menu, event handling, drawing
├── game_manager.py     # GameManager: rules, win/lose, state machine
├── entities.py         # Entity base class + Elder/Child/Monkey/Hornbill/Dog/Durian
├── boat.py             # Boat (sampan) class
├── level.py            # Level class: puzzle rules and timer settings
├── translations.py     # English/Malay text dictionary (bilingual bonus)
├── ui.py                # Button and Timer UI helper classes
├── assets/
│   ├── images/
│   ├── sounds/
│   └── fonts/
├── test_headless.py    # Automated smoke test (not part of gameplay)
├── requirements.txt
└── README.md
```

## OOP design

| Class | Responsibility |
|---|---|
| `Entity` | Base class for all characters/items (inheritance + polymorphism) |
| `Elder`, `Child`, `Monkey`, `Hornbill`, `Dog`, `Durian` | Entity subclasses |
| `Boat` | Encapsulates loading rules and crossing animation |
| `Level` | Stores forbidden pairs and timer length (composition) |
| `GameManager` | Coordinates entities, boat, level, timer; owns win/lose logic |
| `Button`, `Timer` | Reusable UI components |

## Setup

```bash
pip install -r requirements.txt
python main.py
```

## Puzzle solution (for reference)

The puzzle is solvable in 11 crossings:

1. Take Monkey across
2. Return alone
3. Take Durian across
4. Bring Monkey back
5. Take Hornbill across
6. Return alone
7. Take Child across
8. Return alone
9. Take Dog across
10. Return alone
11. Take Monkey across

## Bonus features implemented

- [x] Menu screen with Start, Instructions, and Exit
- [x] Scoring system (based on time remaining)
- [x] Multiple levels with increasing difficulty (Level 1: 120s timer, normal boat speed. Level 2: 70s timer, slower boat — same proven-solvable puzzle rules)
- [x] Bilingual interface (English/Malay) — toggle button on the main menu

**Note on Level 2 difficulty:** a solver search (see `test_headless.py`) confirmed that adding a 3rd forbidden pair to this 5-entity puzzle makes it mathematically unsolvable, since only the Child is a fully neutral buffer. Level 2 instead raises difficulty with a much shorter timer and a slower boat — genuinely harder, while staying solvable.

## Author

Nabilah — SWC3643 Python Programming Language, UPTM
