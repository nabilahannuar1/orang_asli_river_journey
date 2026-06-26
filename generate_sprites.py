"""
generate_sprites.py
Generates cartoon-style PNG sprite images for all game entities.
Run this ONCE to create the images in assets/images/.

After running, you can replace any PNG with your own image of the
same filename and the game will use it automatically.
"""

import os
import pygame
import math

pygame.init()

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "assets", "images")
os.makedirs(OUTPUT_DIR, exist_ok=True)

SIZE = 80  # all sprites are 80x80 px


def save(surface, name):
    path = os.path.join(OUTPUT_DIR, name)
    pygame.image.save(surface, path)
    print(f"  Saved: {name}")


def base_surface(bg_color=None):
    surf = pygame.Surface((SIZE, SIZE), pygame.SRCALPHA)
    surf.fill((0, 0, 0, 0))  # transparent background
    if bg_color:
        pygame.draw.circle(surf, bg_color, (40, 45), 36)
        pygame.draw.circle(surf, (0, 0, 0, 180), (40, 45), 36, 2)
    return surf


# ── TOK BATIN (Elder) ────────────────────────────────────────────────────────
def draw_tok_batin():
    surf = base_surface((180, 120, 60))
    # Body / baju
    pygame.draw.ellipse(surf, (139, 90, 43), (18, 42, 44, 30))
    # Head
    pygame.draw.circle(surf, (210, 170, 120), (40, 32), 14)
    # Songkok (hat)
    pygame.draw.rect(surf, (30, 30, 30), (27, 16, 26, 10), border_radius=3)
    pygame.draw.rect(surf, (50, 50, 50), (24, 24, 32, 5), border_radius=2)
    # Eyes
    pygame.draw.circle(surf, (40, 20, 10), (35, 32), 2)
    pygame.draw.circle(surf, (40, 20, 10), (45, 32), 2)
    # Smile
    pygame.draw.arc(surf, (120, 60, 30), (33, 34, 14, 8), math.pi, 2 * math.pi, 2)
    # White beard
    pygame.draw.ellipse(surf, (230, 230, 230), (33, 40, 14, 8))
    # Walking stick
    pygame.draw.line(surf, (100, 60, 20), (58, 42), (65, 72), 3)
    pygame.draw.circle(surf, (80, 40, 10), (65, 72), 3)
    return surf


# ── CHILD ────────────────────────────────────────────────────────────────────
def draw_child():
    surf = base_surface((247, 202, 201))
    # Body
    pygame.draw.ellipse(surf, (220, 100, 80), (22, 45, 36, 26))
    # Head
    pygame.draw.circle(surf, (210, 170, 120), (40, 32), 13)
    # Hair
    pygame.draw.arc(surf, (80, 40, 10), (27, 18, 26, 18), 0, math.pi, 6)
    # Eyes
    pygame.draw.circle(surf, (40, 20, 10), (35, 31), 2)
    pygame.draw.circle(surf, (40, 20, 10), (45, 31), 2)
    # Big smile
    pygame.draw.arc(surf, (180, 60, 40), (32, 33, 16, 10), math.pi, 2 * math.pi, 2)
    # Rosy cheeks
    pygame.draw.circle(surf, (255, 150, 130, 120), (31, 36), 4)
    pygame.draw.circle(surf, (255, 150, 130, 120), (49, 36), 4)
    return surf


# ── MONKEY ───────────────────────────────────────────────────────────────────
def draw_monkey():
    surf = base_surface((180, 130, 70))
    # Body
    pygame.draw.ellipse(surf, (139, 90, 43), (20, 44, 40, 26))
    # Head
    pygame.draw.circle(surf, (139, 90, 43), (40, 30), 16)
    # Face patch
    pygame.draw.ellipse(surf, (210, 170, 120), (30, 28, 20, 14))
    # Ears
    pygame.draw.circle(surf, (139, 90, 43), (22, 28), 7)
    pygame.draw.circle(surf, (210, 170, 120), (22, 28), 4)
    pygame.draw.circle(surf, (139, 90, 43), (58, 28), 7)
    pygame.draw.circle(surf, (210, 170, 120), (58, 28), 4)
    # Eyes
    pygame.draw.circle(surf, (30, 15, 5), (35, 27), 3)
    pygame.draw.circle(surf, (30, 15, 5), (45, 27), 3)
    pygame.draw.circle(surf, (255, 255, 255), (36, 26), 1)
    pygame.draw.circle(surf, (255, 255, 255), (46, 26), 1)
    # Nostrils
    pygame.draw.circle(surf, (100, 60, 20), (37, 34), 2)
    pygame.draw.circle(surf, (100, 60, 20), (43, 34), 2)
    # Curly tail
    points = [(60, 50), (68, 44), (72, 52), (65, 58), (60, 54)]
    pygame.draw.lines(surf, (100, 65, 20), False, points, 3)
    return surf


# ── HORNBILL ─────────────────────────────────────────────────────────────────
def draw_hornbill():
    surf = base_surface((40, 100, 80))
    # Body (black)
    pygame.draw.ellipse(surf, (30, 30, 30), (18, 38, 44, 28))
    # White belly
    pygame.draw.ellipse(surf, (240, 240, 240), (26, 44, 28, 18))
    # Head
    pygame.draw.circle(surf, (30, 30, 30), (40, 28), 14)
    # Casque (yellow ridge on top of beak)
    casque_pts = [(26, 22), (54, 22), (58, 16), (24, 16)]
    pygame.draw.polygon(surf, (255, 180, 0), casque_pts)
    # Beak
    pygame.draw.polygon(surf, (255, 140, 0), [(26, 26), (54, 26), (56, 34), (24, 34)])
    pygame.draw.polygon(surf, (200, 100, 0), [(26, 34), (54, 34), (52, 40), (28, 40)])
    # Eye
    pygame.draw.circle(surf, (255, 0, 0), (40, 26), 4)
    pygame.draw.circle(surf, (0, 0, 0), (40, 26), 2)
    # Wing hint
    pygame.draw.arc(surf, (50, 50, 50), (10, 38, 30, 22), 0, math.pi, 4)
    pygame.draw.arc(surf, (50, 50, 50), (40, 38, 30, 22), 0, math.pi, 4)
    return surf


# ── DOG ──────────────────────────────────────────────────────────────────────
def draw_dog():
    surf = base_surface((160, 140, 110))
    # Body
    pygame.draw.ellipse(surf, (180, 150, 100), (16, 42, 50, 26))
    # Head
    pygame.draw.circle(surf, (180, 150, 100), (38, 28), 15)
    # Floppy ears
    pygame.draw.ellipse(surf, (140, 110, 70), (16, 22, 14, 22))
    pygame.draw.ellipse(surf, (140, 110, 70), (50, 22, 14, 22))
    # Snout
    pygame.draw.ellipse(surf, (210, 180, 140), (30, 32, 18, 12))
    # Nose
    pygame.draw.ellipse(surf, (60, 40, 30), (35, 31, 10, 7))
    # Eyes
    pygame.draw.circle(surf, (50, 30, 10), (33, 24), 3)
    pygame.draw.circle(surf, (50, 30, 10), (46, 24), 3)
    pygame.draw.circle(surf, (255, 255, 255), (34, 23), 1)
    pygame.draw.circle(surf, (255, 255, 255), (47, 23), 1)
    # Tongue
    pygame.draw.ellipse(surf, (220, 80, 80), (37, 38, 8, 8))
    # Tail
    pygame.draw.arc(surf, (160, 130, 80), (56, 36, 18, 18), math.pi / 2, math.pi * 1.8, 4)
    return surf


# ── DURIAN ───────────────────────────────────────────────────────────────────
def draw_durian():
    surf = base_surface((154, 178, 64))
    # Main body (oval)
    pygame.draw.ellipse(surf, (180, 160, 40), (14, 22, 52, 42))
    # Spikes
    spike_color = (100, 120, 20)
    spike_positions = [
        (40, 10), (28, 14), (52, 14),
        (18, 26), (62, 26),
        (16, 42), (64, 42),
        (22, 56), (58, 56),
        (40, 68),
    ]
    for sx, sy in spike_positions:
        cx, cy = 40, 43
        angle = math.atan2(sy - cy, sx - cx)
        tip_x = sx + int(10 * math.cos(angle))
        tip_y = sy + int(10 * math.sin(angle))
        pygame.draw.polygon(surf, spike_color, [
            (sx - 4, sy), (sx + 4, sy), (tip_x, tip_y)
        ])
    # Stem
    pygame.draw.line(surf, (80, 100, 20), (40, 22), (40, 10), 4)
    # Leaf
    pygame.draw.ellipse(surf, (60, 140, 40), (38, 6, 16, 8))
    # Segment lines
    pygame.draw.line(surf, (140, 120, 20), (40, 22), (40, 64), 2)
    pygame.draw.line(surf, (140, 120, 20), (20, 36), (60, 50), 2)
    pygame.draw.line(surf, (140, 120, 20), (20, 50), (60, 36), 2)
    return surf


# ── SAMPAN (Boat) ────────────────────────────────────────────────────────────
def draw_sampan():
    surf = pygame.Surface((140, 70), pygame.SRCALPHA)
    surf.fill((0, 0, 0, 0))
    # Hull
    hull_pts = [(5, 20), (135, 20), (125, 60), (15, 60)]
    pygame.draw.polygon(surf, (160, 100, 40), hull_pts)
    pygame.draw.polygon(surf, (100, 60, 20), hull_pts, 3)
    # Wood planks
    for y in [30, 40, 50]:
        pygame.draw.line(surf, (120, 75, 25), (18, y), (122, y), 1)
    # Bamboo paddle
    pygame.draw.line(surf, (180, 160, 80), (100, 5), (115, 55), 3)
    pygame.draw.ellipse(surf, (160, 140, 60), (108, 50, 14, 8))
    # Rope detail
    pygame.draw.line(surf, (200, 180, 100), (15, 22), (15, 58), 2)
    pygame.draw.line(surf, (200, 180, 100), (125, 22), (125, 58), 2)
    return surf


# ── BACKGROUND ───────────────────────────────────────────────────────────────
def draw_background():
    """900x600 jungle river background."""
    surf = pygame.Surface((900, 600))

    # Sky gradient (light to slightly darker)
    for y in range(380):
        ratio = y / 380
        r = int(120 + 20 * ratio)
        g = int(180 + 10 * ratio)
        b = int(120 + 20 * ratio)
        pygame.draw.line(surf, (r, g, b), (0, y), (900, y))

    # Left bank (jungle green)
    pygame.draw.rect(surf, (60, 120, 60), (0, 380, 320, 220))
    # Right bank
    pygame.draw.rect(surf, (60, 120, 60), (580, 380, 320, 220))

    # River (blue with slight shimmer lines)
    pygame.draw.rect(surf, (50, 110, 160), (320, 380, 260, 220))
    for i in range(5):
        y = 400 + i * 38
        pygame.draw.line(surf, (80, 140, 190), (330, y), (570, y), 2)

    # Jungle trees (left bank)
    for tx, ty, tr, tc in [
        (60, 340, 40, (30, 100, 40)),
        (130, 320, 50, (20, 90, 30)),
        (200, 350, 35, (40, 110, 50)),
        (20, 360, 30, (25, 95, 35)),
    ]:
        pygame.draw.circle(surf, tc, (tx, ty), tr)
        pygame.draw.rect(surf, (100, 65, 20), (tx - 6, ty + tr - 10, 12, 30))

    # Jungle trees (right bank)
    for tx, ty, tr, tc in [
        (660, 340, 40, (30, 100, 40)),
        (740, 320, 50, (20, 90, 30)),
        (820, 350, 35, (40, 110, 50)),
        (880, 360, 30, (25, 95, 35)),
    ]:
        pygame.draw.circle(surf, tc, (tx, ty), tr)
        pygame.draw.rect(surf, (100, 65, 20), (tx - 6, ty + tr - 10, 12, 30))

    # Bank edge (dirt/sand strip)
    pygame.draw.rect(surf, (180, 150, 80), (0, 376, 320, 8))
    pygame.draw.rect(surf, (180, 150, 80), (580, 376, 320, 8))

    return surf


# ── GENERATE ALL ─────────────────────────────────────────────────────────────
print("Generating sprites...")
save(draw_tok_batin(), "tok_batin.png")
save(draw_child(),     "child.png")
save(draw_monkey(),    "monkey.png")
save(draw_hornbill(),  "hornbill.png")
save(draw_dog(),       "dog.png")
save(draw_durian(),    "durian.png")
save(draw_sampan(),    "sampan.png")
save(draw_background(), "background.png")
print("\nAll sprites saved to assets/images/")
print("Now run:  python main.py")
pygame.quit()
