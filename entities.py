"""
entities.py
Defines the Entity base class and all character/item subclasses.

OOP concept: Inheritance & Polymorphism.
Every game entity shares common behaviour (position, draw, move) via the
base class. Each subclass defines its own image filename, so swapping a
sprite is as simple as replacing the PNG in assets/images/.
"""

import os
import pygame

ASSETS_DIR = os.path.join(os.path.dirname(__file__), "assets", "images")
_image_cache = {}  # avoids reloading the same file multiple times


def _load_image(filename, size):
    """Load and scale a PNG sprite; returns a fallback surface if file missing."""
    key = (filename, size)
    if key in _image_cache:
        return _image_cache[key]
    path = os.path.join(ASSETS_DIR, filename)
    if os.path.exists(path):
        img = pygame.image.load(path).convert_alpha()
        img = pygame.transform.smoothscale(img, size)
    else:
        # Fallback: coloured rectangle so game still runs without images
        img = pygame.Surface(size, pygame.SRCALPHA)
        img.fill((180, 180, 180, 200))
    _image_cache[key] = img
    return img


class Entity:
    """
    Base class for any character or item that can be transported
    across the river.

    Attributes:
        name (str)     : Display name shown as tooltip label.
        image_file (str): PNG filename inside assets/images/.
        side (str)     : "left" or "right" riverbank.
        on_boat (bool) : Currently riding the sampan.
        rect (Rect)    : Position and size used for drawing & click detection.
    """

    WIDTH  = 60
    HEIGHT = 60

    def __init__(self, name, image_file, fallback_color=(150, 150, 150)):
        self.name           = name
        self.image_file     = image_file
        self.fallback_color = fallback_color
        self.side           = "left"
        self.on_boat        = False
        self.rect           = pygame.Rect(0, 0, Entity.WIDTH, Entity.HEIGHT)
        self._label_font    = None

    def _get_image(self):
        return _load_image(self.image_file, (Entity.WIDTH, Entity.HEIGHT))

    def set_position(self, x, y):
        self.rect.topleft = (x, y)

    def draw(self, surface):
        img = self._get_image()
        surface.blit(img, self.rect)
        # Small name label underneath the sprite
        if self._label_font is None:
            self._label_font = pygame.font.SysFont("arial", 13, bold=True)
        label = self._label_font.render(self.name, True, (255, 255, 255))
        shadow = self._label_font.render(self.name, True, (0, 0, 0))
        lx = self.rect.centerx - label.get_width() // 2
        ly = self.rect.bottom + 2
        surface.blit(shadow, (lx + 1, ly + 1))
        surface.blit(label, (lx, ly))

    def cross_to(self, new_side):
        self.side    = new_side
        self.on_boat = False

    def __repr__(self):
        return f"<{self.__class__.__name__} '{self.name}' side={self.side}>"


class Elder(Entity):
    def __init__(self):
        super().__init__("Tok Batin", "tok_batin.png", (101, 67, 33))


class Child(Entity):
    def __init__(self):
        super().__init__("Child", "child.png", (247, 202, 201))


class Monkey(Entity):
    def __init__(self):
        super().__init__("Monkey", "monkey.png", (139, 90, 43))


class Hornbill(Entity):
    def __init__(self):
        super().__init__("Hornbill", "hornbill.png", (40, 80, 70))


class Dog(Entity):
    def __init__(self):
        super().__init__("Dog", "dog.png", (120, 120, 120))


class Durian(Entity):
    def __init__(self):
        super().__init__("Durian", "durian.png", (154, 178, 64))
