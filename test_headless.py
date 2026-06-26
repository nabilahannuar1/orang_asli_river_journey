"""
test_headless.py
A quick smoke test (NOT part of the submission) that:
1. Verifies every module imports cleanly.
2. Runs the GameManager through the known 7-move optimal solution
   to confirm the rule-checking and win logic are correct.
3. Renders a few frames off-screen to confirm drawing code doesn't crash.

Run with:  xvfb-run -a python test_headless.py
"""

import os
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame
from game_manager import GameManager, STATE_WIN, STATE_PLAYING
from level import Level

pygame.init()
pygame.display.set_mode((900, 600))

print("=== Import check: OK ===")

mgr = GameManager(60, 660, 300)
mgr.start_game()
print("Initial state:", mgr.state)

def find(name):
    return next(e for e in mgr.entities if e.name == name)

def cross_with(entity_name):
    """Board named entity (or None for empty-handed) and cross, waiting for animation."""
    if entity_name:
        e = find(entity_name)
        mgr.try_board(e)
    mgr.depart()
    # fast-forward the boat animation
    while mgr.boat.is_moving:
        mgr.update(16)
    mgr.update(16)

# Verified optimal solution (11 crossings), found via BFS search.
# Mirrors the classic wolf-goat-cabbage structure: Monkey is the shared
# troublemaker that conflicts with both Durian and Hornbill.
sequence = ["Monkey", None, "Durian", "Monkey", "Hornbill", None, "Child", None, "Dog", None, "Monkey"]

for step_num, item in enumerate(sequence, start=1):
    cross_with(item)
    print(f"Step {step_num}: moved '{item}' -> state={mgr.state}, boat_side={mgr.boat.side}")
    if mgr.state != STATE_PLAYING and mgr.state != STATE_WIN:
        print("!! Unexpected lose state:", mgr.state, mgr.violated_pair)
        break

assert mgr.state == STATE_WIN, f"Expected WIN, got {mgr.state}"
print("=== Puzzle solution test: PASSED (reached WIN state) ===")
print("Final score:", mgr.score)

# Render a handful of frames off-screen to make sure draw() doesn't crash
import main as main_module
game = main_module.Game()
game.manager.start_game()
for _ in range(5):
    game.manager.update(16)
    game._draw()
print("=== Render smoke test: PASSED (5 frames drawn without crash) ===")

# --- Bonus feature checks ---

# Level 2 (harder) solvability
mgr2 = GameManager(60, 660, 300)
mgr2.set_level(Level.hard_level())
mgr2.start_game()
print("\nLevel 2 settings: time_limit=", mgr2.level.time_limit, "boat_speed=", mgr2.level.boat_speed)

def find2(name):
    return next(e for e in mgr2.entities if e.name == name)

def cross_with2(entity_name):
    if entity_name:
        e = find2(entity_name)
        mgr2.try_board(e)
    mgr2.depart()
    while mgr2.boat.is_moving:
        mgr2.update(16)
    mgr2.update(16)

for item in sequence:
    cross_with2(item)
assert mgr2.state == STATE_WIN, f"Level 2 expected WIN, got {mgr2.state}"
print("=== Level 2 (harder difficulty) solvability test: PASSED ===")

# Bilingual toggle
print("\nLanguage before:", mgr2.language)
mgr2.toggle_language()
assert mgr2.language == "ms"
print("Language after toggle:", mgr2.language)
print("=== Bilingual toggle test: PASSED ===")

pygame.quit()
print("\nALL TESTS PASSED")
