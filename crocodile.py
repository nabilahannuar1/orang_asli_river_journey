"""
crocodile.py
Defines the Crocodile class — a moving obstacle in Level 3.

The crocodile moves UP and DOWN (bobs in and out of the boat's
crossing path). When it moves DOWN it submerges below the crossing
zone, giving the player a safe window to cross. When it moves UP
it rises into the boat's path and will trigger a lose if the boat
crosses at that moment.

OOP concept: Separate responsibility.
The crocodile is NOT an Entity (cannot be transported).
It is an independent obstacle with its own movement, drawing,
and collision detection logic.
"""

import os
import pygame


class Crocodile:
    """
    A crocodile that bobs up and down in the river.

    UP   = in the boat's crossing path → DANGER
    DOWN = submerged below crossing path → SAFE to cross

    Attributes:
        rect        : Current position and size.
        speed       : Pixels per frame vertical movement.
        direction   : 1 = moving down (safe), -1 = moving up (danger).
        top_limit   : Highest Y the croc rises to (danger zone).
        bottom_limit: Lowest Y the croc sinks to (safe zone).
        in_danger   : True when croc is in the boat's crossing path.
    """

    WIDTH  = 90
    HEIGHT = 45

    def __init__(self, river_left, river_right, river_y, speed=1):
        # Start horizontally centred in the river
        centre_x = river_left + (river_right - river_left) // 2 - self.WIDTH // 2

        self.top_limit    = river_y - 30   # danger zone (in boat path)
        self.bottom_limit = river_y + 80   # safe zone (submerged)

        self.rect      = pygame.Rect(centre_x, self.top_limit,
                                     self.WIDTH, self.HEIGHT)
        self.speed     = speed
        self.direction = 1        # start moving DOWN (safe) so player has time
        self.in_danger = True
        self._image    = None
        self._font     = None

    def update(self):
        """Bob up and down each frame."""
        self.rect.y += self.speed * self.direction

        if self.rect.y >= self.bottom_limit:
            self.rect.y = self.bottom_limit
            self.direction = -1   # reverse — move back up

        elif self.rect.y <= self.top_limit:
            self.rect.y = self.top_limit
            self.direction = 1    # reverse — move back down

        # Croc is dangerous when its top half is visible (above mid danger line)
        self.in_danger = self.rect.y <= self.top_limit + 40

    def check_collision(self, boat_rect):
        """Return True only when croc is in danger zone AND overlaps boat."""
        return self.in_danger and self.rect.colliderect(boat_rect)

    def _get_image(self):
        if self._image is None:
            assets_dir = os.path.join(os.path.dirname(__file__), "assets", "images")
            path = os.path.join(assets_dir, "crocodile.png")
            if os.path.exists(path):
                img = pygame.image.load(path).convert_alpha()
                self._image = pygame.transform.smoothscale(
                    img, (self.WIDTH, self.HEIGHT)
                )
            else:
                self._image = False
        return self._image

    def draw(self, surface):
        # Only draw when croc is at least partially visible (not fully submerged)
        if self.rect.y > self.bottom_limit - 10:
            return

        # Fade croc out as it sinks (alpha based on Y position)
        danger_range = self.bottom_limit - self.top_limit
        submerge_ratio = (self.rect.y - self.top_limit) / danger_range
        alpha = max(60, int(255 * (1 - submerge_ratio * 0.7)))

        img = self._get_image()
        if img:
            temp = img.copy()
            temp.set_alpha(alpha)
            surface.blit(temp, self.rect)
        else:
            color = (200, 40, 40) if self.in_danger else (34, 120, 34)
            temp = pygame.Surface((self.WIDTH, self.HEIGHT), pygame.SRCALPHA)
            pygame.draw.ellipse(temp, (*color, alpha), (0, 0, self.WIDTH, self.HEIGHT))
            pygame.draw.ellipse(temp, (20, 80, 20, alpha), (0, 0, self.WIDTH, self.HEIGHT), 2)
            # Eyes
            pygame.draw.circle(temp, (255, 220, 0), (12, 8), 5)
            pygame.draw.circle(temp, (0, 0, 0), (12, 8), 2)
            pygame.draw.circle(temp, (255, 220, 0), (self.WIDTH - 12, 8), 5)
            pygame.draw.circle(temp, (0, 0, 0), (self.WIDTH - 12, 8), 2)
            surface.blit(temp, self.rect)

        # Draw WARNING label when croc is in danger zone
        if self.in_danger:
            if self._font is None:
                self._font = pygame.font.SysFont("arial", 14, bold=True)
            warn = self._font.render("⚠ WAIT!", True, (255, 60, 60))
            surface.blit(warn, (
                self.rect.centerx - warn.get_width() // 2,
                self.rect.y - 22
            ))

        # Draw SAFE label when croc is submerging
        elif submerge_ratio > 0.4:
            if self._font is None:
                self._font = pygame.font.SysFont("arial", 14, bold=True)
            safe = self._font.render("✓ CROSS NOW!", True, (60, 200, 60))
            surface.blit(safe, (
                self.rect.centerx - safe.get_width() // 2,
                self.rect.y - 22
            ))
