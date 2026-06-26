"""
main.py
Entry point for Orang Asli River Journey.

Handles: window setup, the game loop, keyboard/mouse event handling,
menu screen, pause, restart, and drawing each game state.

Run with:  python main.py
"""

import sys
import pygame

from game_manager import (
    GameManager,
    STATE_MENU,
    STATE_INSTRUCTIONS,
    STATE_PLAYING,
    STATE_WIN,
    STATE_LOSE_RULE,
    STATE_LOSE_TIME,
    STATE_LOSE_CROC,
    STATE_PAUSED,
)
from level import Level
from translations import t
import os
from ui import Button

# ── Sound Manager ─────────────────────────────────────────────────────────────
class SoundManager:
    """Loads and plays WAV sound effects. Silently skips missing files."""

    SOUND_DIR = os.path.join(os.path.dirname(__file__), "assets", "sounds")

    def __init__(self):
        self._sounds = {}
        if pygame.mixer.get_init():
            for name in ("splash", "win", "lose", "click", "board"):
                path = os.path.join(self.SOUND_DIR, f"{name}.wav")
                if os.path.exists(path):
                    try:
                        self._sounds[name] = pygame.mixer.Sound(path)
                    except Exception:
                        pass

    def play_music(self):
        """Start looping the menu background music."""
        path = os.path.join(self.SOUND_DIR, "menu_music.wav")
        if os.path.exists(path):
            try:
                pygame.mixer.music.load(path)
                pygame.mixer.music.set_volume(0.5)
                pygame.mixer.music.play(-1)  # -1 = loop forever
            except Exception:
                pass

    def stop_music(self):
        """Stop the background music."""
        try:
            pygame.mixer.music.stop()
        except Exception:
            pass

    def play(self, name):
        sound = self._sounds.get(name)
        if sound:
            sound.play()


# ----------------------------------------------------------------------
# Window / constants
# ----------------------------------------------------------------------
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 600
FPS = 60

SKY_COLOR = (160, 200, 170)
RIVER_COLOR = (70, 130, 160)
BANK_COLOR = (90, 150, 90)

LEFT_BANK_X = 60
RIGHT_BANK_X = 660
RIVER_X = 320
RIVER_WIDTH = 260
BOAT_Y = 330  # moved higher


class Game:
    """Top-level application class: owns the window and the GameManager."""

    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        pygame.display.set_caption("Orang Asli River Journey")
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE)
        self.clock = pygame.time.Clock()

        self.title_font = pygame.font.SysFont("arial", 40, bold=True)
        self.body_font = pygame.font.SysFont("arial", 20)
        self.small_font = pygame.font.SysFont("arial", 16)

        self.manager = GameManager(LEFT_BANK_X, RIGHT_BANK_X, BOAT_Y)

        self._build_buttons()
        self.sounds = SoundManager()
        self.sounds.play_music()
        self.running = True

    def _build_buttons(self):
        cx = SCREEN_WIDTH // 2

        # Menu screen buttons (text refreshed each frame via _label() for bilingual support)
        self.btn_start = Button(cx - 100, 230, 200, 46, "Start Game")
        self.btn_level1 = Button(cx - 100, 286, 200, 40, "Level 1: Easy", bg_color=(70, 130, 90))
        self.btn_level2 = Button(cx - 100, 332, 200, 40, "Level 2: Hard", bg_color=(70, 130, 90))
        self.btn_level3 = Button(cx - 100, 378, 200, 40, "Level 3: Croc!", bg_color=(180, 80, 40))
        self.btn_instructions = Button(cx - 100, 428, 200, 40, "Instructions", bg_color=(80, 100, 150))
        self.btn_exit = Button(cx - 100, 478, 200, 40, "Exit", bg_color=(150, 70, 70))
        self.btn_language = Button(cx - 100, 524, 200, 36, "Bahasa: EN", bg_color=(120, 100, 60))

        self.btn_back = Button(cx - 100, 500, 200, 50, "Back", bg_color=(80, 100, 150))

        self.btn_depart = Button(SCREEN_WIDTH - 160, 20, 130, 44, "Cross River")
        self.btn_pause = Button(SCREEN_WIDTH - 160, 74, 130, 40, "Pause", bg_color=(150, 130, 50))

        self.btn_restart = Button(cx - 100, 380, 200, 50, "Restart", bg_color=(70, 130, 90))
        self.btn_menu = Button(cx - 100, 450, 200, 50, "Main Menu", bg_color=(80, 100, 150))
        self.btn_resume = Button(cx - 100, 280, 200, 50, "Resume")

    def _refresh_button_labels(self):
        """Re-translate every button's text based on the current language."""
        lang = self.manager.language
        self.btn_start.text = t("start", lang)
        self.btn_level1.text = t("level_1", lang)
        self.btn_level2.text = t("level_2", lang)
        self.btn_level3.text = "Level 3: Croc! 🐊" if lang == "en" else "Tahap 3: Buaya! 🐊"
        self.btn_instructions.text = t("instructions", lang)
        self.btn_exit.text = t("exit", lang)
        self.btn_language.text = t("language_button", lang)
        self.btn_back.text = t("back", lang)
        self.btn_depart.text = t("cross_river", lang)
        self.btn_pause.text = t("pause", lang)
        self.btn_restart.text = t("restart", lang)
        self.btn_menu.text = t("main_menu", lang)
        self.btn_resume.text = t("resume", lang)

    # --------------------------------------------------------------
    # Main loop
    # --------------------------------------------------------------

    def run(self):
        # Render to fixed virtual surface, then scale to window size
        virtual = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        while self.running:
            dt_ms = self.clock.tick(FPS)
            self._handle_events(virtual)
            self.manager.update(dt_ms)
            # Draw to virtual surface
            old_screen = self.screen
            self.screen = virtual
            self._draw()
            self.screen = old_screen
            # Scale virtual to window with letterbox (black bars)
            win_w, win_h = self.screen.get_size()
            scale = min(win_w / SCREEN_WIDTH, win_h / SCREEN_HEIGHT)
            sw, sh = int(SCREEN_WIDTH * scale), int(SCREEN_HEIGHT * scale)
            ox, oy = (win_w - sw) // 2, (win_h - sh) // 2
            scaled = pygame.transform.smoothscale(virtual, (sw, sh))
            self.screen.fill((0, 0, 0))
            self.screen.blit(scaled, (ox, oy))
            pygame.display.flip()
        pygame.quit()
        sys.exit()

    def _handle_events(self, virtual=None):
        win_w, win_h = self.screen.get_size()
        if virtual:
            scale = min(win_w / SCREEN_WIDTH, win_h / SCREEN_HEIGHT)
            sw, sh = int(SCREEN_WIDTH * scale), int(SCREEN_HEIGHT * scale)
            ox, oy = (win_w - sw) // 2, (win_h - sh) // 2
        else:
            scale, ox, oy = 1, 0, 0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.VIDEORESIZE:
                self.screen = pygame.display.set_mode(
                    (event.w, event.h), pygame.RESIZABLE
                )

            elif event.type == pygame.KEYDOWN:
                self._handle_keydown(event)

            elif event.type == pygame.MOUSEBUTTONDOWN:
                # Convert real mouse pos to virtual screen coordinates
                rx, ry = event.pos
                vx = int((rx - ox) / scale)
                vy = int((ry - oy) / scale)
                virtual_event = pygame.event.Event(
                    pygame.MOUSEBUTTONDOWN,
                    {'pos': (vx, vy), 'button': event.button}
                )
                self._handle_click(virtual_event)

    def _handle_keydown(self, event):
        if event.key == pygame.K_ESCAPE:
            if self.manager.state in (STATE_PLAYING, STATE_PAUSED):
                self.manager.toggle_pause()
        elif event.key == pygame.K_SPACE:
            if self.manager.state == STATE_PLAYING:
                self.manager.depart()
        elif event.key == pygame.K_r:
            if self.manager.state in (STATE_WIN, STATE_LOSE_RULE, STATE_LOSE_TIME, STATE_LOSE_CROC, STATE_PLAYING, STATE_PAUSED):
                self.manager.start_game()

    def _handle_click(self, event):
        state = self.manager.state

        if state == STATE_MENU:
            if self.btn_start.is_clicked(event):
                self.sounds.play("click")
                self.sounds.stop_music()
                self.manager.start_game()
            elif self.btn_level1.is_clicked(event):
                self.manager.set_level(Level.default_level())
            elif self.btn_level2.is_clicked(event):
                self.manager.set_level(Level.hard_level())
            elif self.btn_level3.is_clicked(event):
                self.manager.set_level(Level.crocodile_level())
            elif self.btn_instructions.is_clicked(event):
                self.manager.state = STATE_INSTRUCTIONS
            elif self.btn_exit.is_clicked(event):
                self.running = False
            elif self.btn_language.is_clicked(event):
                self.manager.toggle_language()

        elif state == STATE_INSTRUCTIONS:
            if self.btn_back.is_clicked(event):
                self.manager.state = STATE_MENU

        elif state == STATE_PLAYING:
            if self.btn_depart.is_clicked(event):
                self.sounds.play("splash")
                self.manager.depart()
            elif self.btn_pause.is_clicked(event):
                self.manager.toggle_pause()
            else:
                self._handle_entity_click(event)

        elif state == STATE_PAUSED:
            if self.btn_resume.is_clicked(event):
                self.manager.toggle_pause()
            elif self.btn_menu.is_clicked(event):
                self.manager.state = STATE_MENU
                self.sounds.play_music()

        elif state in (STATE_WIN, STATE_LOSE_RULE, STATE_LOSE_TIME, STATE_LOSE_CROC):
            if self.btn_restart.is_clicked(event):
                self.sounds.play("click")
                self._win_played = False
                self._lose_played = False
                self.manager.start_game()
            elif self.btn_menu.is_clicked(event):
                self.manager.state = STATE_MENU
                self.sounds.play_music()

    def _handle_entity_click(self, event):
        """Clicking an entity on the bank boards it; clicking it on the boat unboards it."""
        for e in self.manager.entities:
            if e is self.manager.elder:
                continue
            if e.rect.collidepoint(event.pos):
                if e.on_boat:
                    self.manager.try_unboard(e)
                else:
                    self.manager.try_board(e)
                    self.sounds.play("board")
                break

    # --------------------------------------------------------------
    # Drawing
    # --------------------------------------------------------------

    def _draw(self):
        self._refresh_button_labels()
        state = self.manager.state
        if state == STATE_MENU:
            self._draw_menu()
        elif state == STATE_INSTRUCTIONS:
            self._draw_instructions()
        elif state in (STATE_PLAYING, STATE_PAUSED):
            self._draw_gameplay()
            if state == STATE_PAUSED:
                self._draw_pause_overlay()
        elif state == STATE_WIN:
            if not hasattr(self, '_win_played'):
                self.sounds.play('win'); self._win_played = True
            self._draw_end_screen(t("win_message", self.manager.language), (60, 140, 70))
        elif state == STATE_LOSE_RULE:
            if not hasattr(self, '_lose_played'):
                self.sounds.play('lose'); self._lose_played = True
            a, b = self.manager.violated_pair
            lang = self.manager.language
            if lang == "ms":
                msg = f"Alamak! {a} dan {b} ditinggalkan bersendirian!"
            else:
                msg = f"Oh no! {a} and {b} were left alone!"
            self._draw_end_screen(msg, (150, 60, 60))
        elif state == STATE_LOSE_TIME:
            if not hasattr(self, '_lose_played'):
                self.sounds.play('lose'); self._lose_played = True
            self._draw_end_screen(t("lose_time_message", self.manager.language), (150, 60, 60))
        elif state == STATE_LOSE_CROC:
            if not hasattr(self, '_lose_played'):
                self.sounds.play('lose'); self._lose_played = True
            lang = self.manager.language
            msg = "Dimakan buaya! 🐊" if lang == "ms" else "The crocodile got you! 🐊"
            self._draw_end_screen(msg, (120, 40, 20))

    def _draw_menu(self):
        lang = self.manager.language
        self.screen.fill(SKY_COLOR)
        title = self.title_font.render(t("title", lang), True, (30, 60, 30))
        self.screen.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, 100)))

        subtitle = self.body_font.render(t("subtitle", lang), True, (40, 70, 40))
        self.screen.blit(subtitle, subtitle.get_rect(center=(SCREEN_WIDTH // 2, 140)))

        # Show which level is currently selected
        lvl = self.manager.level.number
        if lvl == 1:
            active_label = t("level_1", lang)
        elif lvl == 2:
            active_label = t("level_2", lang)
        else:
            active_label = "Level 3: Croc! 🐊" if lang == "en" else "Tahap 3: Buaya! 🐊"
        active_surf = self.small_font.render(f"Selected: {active_label}", True, (30, 60, 30))
        self.screen.blit(active_surf, active_surf.get_rect(center=(SCREEN_WIDTH // 2, 170)))

        self.btn_start.draw(self.screen)
        self._highlight_if_selected(self.btn_level1, self.manager.level.number == 1)
        self._highlight_if_selected(self.btn_level2, self.manager.level.number == 2)
        self._highlight_if_selected(self.btn_level3, self.manager.level.number == 3)
        self.btn_instructions.draw(self.screen)
        self.btn_exit.draw(self.screen)
        self.btn_language.draw(self.screen)

    def _highlight_if_selected(self, button, selected):
        """Draw a level-select button with an extra border if it's the active level."""
        button.draw(self.screen)
        if selected:
            pygame.draw.rect(self.screen, (255, 215, 0), button.rect, width=3, border_radius=10)

    def _draw_instructions(self):
        lang = self.manager.language
        self.screen.fill(SKY_COLOR)
        title = self.title_font.render(t("how_to_play", lang), True, (30, 60, 30))
        self.screen.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, 70)))

        lines = [
            t("instr_line1", lang),
            t("instr_line2", lang),
            t("instr_line3", lang),
            t("instr_line4", lang),
            "",
            t("instr_rules_title", lang),
            t("instr_rule1", lang),
            t("instr_rule2", lang),
            t("instr_rule3", lang),
            "",
            t("instr_footer", lang),
            t("instr_controls", lang),
        ]
        y = 130
        for line in lines:
            surf = self.body_font.render(line, True, (30, 40, 30))
            self.screen.blit(surf, (90, y))
            y += 30

        self.btn_back.draw(self.screen)

    def _draw_gameplay(self):
        # Draw background (PNG if available, else plain colour fallback)
        bg = self.manager.boat.get_background()
        if bg:
            self.screen.blit(bg, (0, 0))
        else:
            self.screen.fill(SKY_COLOR)
            pygame.draw.rect(self.screen, BANK_COLOR, (0, 380, RIVER_X, SCREEN_HEIGHT - 380))
            pygame.draw.rect(self.screen, BANK_COLOR, (RIVER_X + RIVER_WIDTH, 380, SCREEN_WIDTH, SCREEN_HEIGHT - 380))
            pygame.draw.rect(self.screen, RIVER_COLOR, (RIVER_X, 380, RIVER_WIDTH, SCREEN_HEIGHT - 380))

        # Boat + bank entities (exclude Elder — drawn separately below)
        self.manager.layout_bank_entities()
        for e in self.manager.entities:
            if not e.on_boat and e is not self.manager.elder:
                e.draw(self.screen)
        self.manager.boat.draw(self.screen)

        # Draw Elder standing on his current bank (or on boat during crossing)
        elder = self.manager.elder
        if self.manager.boat.is_moving:
            # Elder is on the boat — boat.draw() handles drawing passenger,
            # so just draw Elder at boat position
            elder.set_position(
                self.manager.boat.rect.centerx - elder.rect.width // 2,
                self.manager.boat.rect.y - elder.rect.height - 4,
            )
            elder.draw(self.screen)
        else:
            # Elder standing on bank
            if elder.side == "left":
                elder.set_position(LEFT_BANK_X, 320)
            else:
                elder.set_position(RIGHT_BANK_X, 320)
            elder.draw(self.screen)

        # HUD
        self.manager.timer.draw(self.screen, 20, 20)
        lang = self.manager.language
        level_label = self.small_font.render(
            f"{t('level_label', lang)} {self.manager.level.number}", True, (255, 255, 255)
        )
        self.screen.blit(level_label, (20, 60))

        self.btn_depart.draw(self.screen)
        self.btn_pause.draw(self.screen)

        # Draw crocodile on top if Level 3
        if self.manager.crocodile is not None:
            self.manager.crocodile.draw(self.screen)

    def _draw_pause_overlay(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))

        title = self.title_font.render(t("paused", self.manager.language), True, (255, 255, 255))
        self.screen.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, 220)))

        self.btn_resume.draw(self.screen)
        self.btn_menu.draw(self.screen)

    def _draw_end_screen(self, message, color):
        self.screen.fill(color)
        title = self.title_font.render(message, True, (255, 255, 255))
        self.screen.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, 220)))

        if self.manager.state == STATE_WIN:
            lang = self.manager.language
            score_text = self.body_font.render(
                f"{t('score_label', lang)}: {self.manager.score}  "
                f"({t('time_left_label', lang)}: {self.manager.timer.seconds_left()}s)",
                True, (255, 255, 255),
            )
            self.screen.blit(score_text, score_text.get_rect(center=(SCREEN_WIDTH // 2, 270)))

        self.btn_restart.draw(self.screen)
        self.btn_menu.draw(self.screen)


if __name__ == "__main__":
    Game().run()
