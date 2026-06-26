"""
ui.py
Small reusable UI classes: Button and Timer.

OOP concept demonstrated: Single Responsibility.
Each class only knows how to do one thing (draw a clickable
button / track and draw a countdown), keeping main.py readable.
"""

import pygame


class Button:
    """A simple clickable rectangular button with a text label."""

    def __init__(self, x, y, width, height, text, bg_color=(70, 130, 90),
                 text_color=(255, 255, 255), font_size=22):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.bg_color = bg_color
        self.hover_color = tuple(min(c + 25, 255) for c in bg_color)
        self.text_color = text_color
        self.font = pygame.font.SysFont("arial", font_size, bold=True)

    def draw(self, surface):
        mouse_pos = pygame.mouse.get_pos()
        color = self.hover_color if self.rect.collidepoint(mouse_pos) else self.bg_color
        pygame.draw.rect(surface, color, self.rect, border_radius=10)
        pygame.draw.rect(surface, (30, 30, 30), self.rect, width=2, border_radius=10)

        text_surf = self.font.render(self.text, True, self.text_color)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)

    def is_clicked(self, event):
        """Return True if this button was clicked in the given MOUSEBUTTONDOWN event."""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            return self.rect.collidepoint(event.pos)
        return False


class Timer:
    """Countdown timer with a draw() method for the HUD."""

    def __init__(self, seconds):
        self.total_seconds = seconds
        self.remaining_ms = seconds * 1000
        self.running = False
        self.font = pygame.font.SysFont("arial", 28, bold=True)

    def start(self):
        self.running = True

    def pause(self):
        self.running = False

    def reset(self, seconds=None):
        if seconds is not None:
            self.total_seconds = seconds
        self.remaining_ms = self.total_seconds * 1000
        self.running = False

    def tick(self, dt_ms):
        """Advance the timer by dt_ms milliseconds. Call once per frame."""
        if self.running and self.remaining_ms > 0:
            self.remaining_ms = max(0, self.remaining_ms - dt_ms)

    def is_expired(self):
        return self.remaining_ms <= 0

    def seconds_left(self):
        return self.remaining_ms // 1000

    def draw(self, surface, x, y):
        seconds = self.seconds_left()
        color = (200, 40, 40) if seconds <= 20 else (250, 250, 250)
        label = f"Time: {seconds}s"
        text_surf = self.font.render(label, True, color)
        surface.blit(text_surf, (x, y))
