"""
boat.py
Defines the Boat (sampan) class. Uses a PNG sprite if available,
falls back to a drawn rectangle otherwise.
"""

import os
import pygame

ASSETS_DIR = os.path.join(os.path.dirname(__file__), "assets", "images")


class Boat:
    """
    The sampan. Always carries the Elder plus at most ONE other entity.
    """

    WIDTH  = 140
    HEIGHT = 70

    def __init__(self, left_x, right_x, y, cross_speed=6):
        self.side        = "left"
        self.passenger   = None
        self.is_moving   = False
        self.left_x      = left_x
        self.right_x     = right_x
        self.target_x    = left_x
        self.rect        = pygame.Rect(left_x, y, Boat.WIDTH, Boat.HEIGHT)
        self.cross_speed = cross_speed
        self._image      = None
        self._bg_image   = None

    def _get_image(self):
        if self._image is None:
            path = os.path.join(ASSETS_DIR, "sampan.png")
            if os.path.exists(path):
                img = pygame.image.load(path).convert_alpha()
                self._image = pygame.transform.smoothscale(
                    img, (Boat.WIDTH, Boat.HEIGHT)
                )
            else:
                self._image = False  # sentinel: no image
        return self._image

    def get_background(self):
        """Load and cache the background image (called by main.py)."""
        if self._bg_image is None:
            path = os.path.join(ASSETS_DIR, "background.png")
            if os.path.exists(path):
                img = pygame.image.load(path).convert()
                self._bg_image = pygame.transform.smoothscale(img, (900, 600))
            else:
                self._bg_image = False
        return self._bg_image

    def can_load(self, entity):
        return (
            not self.is_moving
            and self.passenger is None
            and entity.side == self.side
        )

    def load(self, entity):
        if self.can_load(entity):
            self.passenger  = entity
            entity.on_boat  = True
            return True
        return False

    def unload(self):
        passenger = self.passenger
        if passenger is not None:
            passenger.on_boat = False
            passenger.side    = self.side
        self.passenger = None
        return passenger

    def start_crossing(self):
        if not self.is_moving:
            self.is_moving = True
            self.target_x  = self.right_x if self.side == "left" else self.left_x

    def update(self):
        if not self.is_moving:
            return False
        if self.rect.x < self.target_x:
            self.rect.x = min(self.rect.x + self.cross_speed, self.target_x)
        elif self.rect.x > self.target_x:
            self.rect.x = max(self.rect.x - self.cross_speed, self.target_x)
        if self.rect.x == self.target_x:
            self.is_moving = False
            self.side = "right" if self.side == "left" else "left"
            if self.passenger is not None:
                self.passenger.side = self.side
            return True
        return False

    def draw(self, surface):
        img = self._get_image()
        if img:
            surface.blit(img, self.rect)
        else:
            pygame.draw.rect(surface, (180, 130, 70), self.rect, border_radius=14)
            pygame.draw.rect(surface, (90, 60, 30),   self.rect, width=3, border_radius=14)

        if self.passenger is not None:
            self.passenger.set_position(
                self.rect.centerx - self.passenger.rect.width  // 2,
                self.rect.y       - self.passenger.rect.height - 4,
            )
            self.passenger.draw(surface)
