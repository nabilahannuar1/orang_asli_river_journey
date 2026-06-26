"""
game_manager.py
Defines the GameManager class: the "brain" of the game.

OOP concept demonstrated: Aggregation + central control.
GameManager holds references to all Entity objects, the Boat,
and the Level, and is responsible for checking rules and deciding
win/lose state -- main.py simply asks GameManager for the answer.
"""

from entities import Elder, Child, Monkey, Hornbill, Dog, Durian
from boat import Boat
from level import Level
from ui import Timer
from crocodile import Crocodile


# Game states
STATE_MENU       = "menu"
STATE_INSTRUCTIONS = "instructions"
STATE_PLAYING    = "playing"
STATE_WIN        = "win"
STATE_LOSE_RULE  = "lose_rule"
STATE_LOSE_TIME  = "lose_time"
STATE_LOSE_CROC  = "lose_croc"
STATE_PAUSED     = "paused"

RIVER_LEFT  = 320
RIVER_RIGHT = 580
RIVER_MID_Y = 365  # matches new boat Y=360


class GameManager:
    """
    Owns and coordinates all game objects: entities, boat, level, timer.

    Attributes:
        entities (list[Entity]): All transportable characters/items.
        boat (Boat): The sampan.
        level (Level): Active puzzle rules and timer length.
        timer (Timer): Countdown timer instance.
        state (str): Current game state (see STATE_* constants above).
        violated_pair (tuple|None): Which rule was broken, for the lose screen.
        score (int): Points earned (time-based bonus for the scoring bonus challenge).
    """

    def __init__(self, left_x, right_x, boat_y, level=None):
        self.left_x = left_x
        self.right_x = right_x
        self.boat_y = boat_y

        self.level = level or Level.default_level()
        self.timer = Timer(self.level.time_limit)
        self.boat = Boat(left_x, right_x, boat_y, cross_speed=self.level.boat_speed)

        self.entities = []
        self.elder = None
        self.state = STATE_MENU
        self.violated_pair = None
        self.score = 0
        self.language = "en"
        self.crocodile = None   # only exists in Level 3

        self._build_entities()

    def set_level(self, level):
        """Switch the active level (used by Level 1 / Level 2 menu buttons)."""
        self.level = level

    def toggle_language(self):
        self.language = "ms" if self.language == "en" else "en"

    def _build_entities(self):
        """Create fresh instances of all entities for a new game/level."""
        self.elder = Elder()
        self.entities = [
            self.elder,
            Child(),
            Monkey(),
            Hornbill(),
            Dog(),
            Durian(),
        ]
        for e in self.entities:
            e.side = "left"
            e.on_boat = False

    def start_game(self):
        """Reset state and begin playing the currently selected level."""
        self._build_entities()
        self.boat = Boat(self.left_x, self.right_x, self.boat_y,
                         cross_speed=self.level.boat_speed)
        self.timer.reset(self.level.time_limit)
        self.timer.start()
        self.state = STATE_PLAYING
        self.violated_pair = None
        self.score = 0

        # Spawn crocodile only for Level 3
        if self.level.has_crocodile:
            self.crocodile = Crocodile(
                river_left=RIVER_LEFT,
                river_right=RIVER_RIGHT,
                river_y=RIVER_MID_Y,
                speed=1,  # slow bob so player has fair window to cross
            )
        else:
            self.crocodile = None

    def toggle_pause(self):
        if self.state == STATE_PLAYING:
            self.state = STATE_PAUSED
            self.timer.pause()
        elif self.state == STATE_PAUSED:
            self.state = STATE_PLAYING
            self.timer.start()

    # ------------------------------------------------------------------
    # Core gameplay actions
    # ------------------------------------------------------------------

    def try_board(self, entity):
        """Attempt to load an entity onto the boat (Elder boards automatically)."""
        if self.state != STATE_PLAYING or self.boat.is_moving:
            return

        if entity is self.elder:
            return  # Elder is implicit; doesn't take the passenger slot

        if entity.side == self.boat.side and not entity.on_boat:
            self.boat.load(entity)

    def try_unboard(self, entity):
        """Remove a boarded entity back onto the current bank (before departure)."""
        if self.boat.passenger is entity and not self.boat.is_moving:
            self.boat.unload()

    def depart(self):
        """
        Send the boat across the river. The Elder always travels with it.
        After arrival, rule-violation and win checks run automatically.
        """
        if self.state != STATE_PLAYING or self.boat.is_moving:
            return
        if self.elder.side != self.boat.side:
            return  # safety check; shouldn't happen
        self.boat.start_crossing()
        self.elder.on_boat = True

    def update(self, dt_ms):
        """Call once per frame: advances boat animation, timer, crocodile, checks end conditions."""
        if self.state != STATE_PLAYING:
            return

        self.timer.tick(dt_ms)

        # Update crocodile and check collision with moving boat
        if self.crocodile is not None:
            self.crocodile.update()
            if self.boat.is_moving:
                if self.crocodile.check_collision(self.boat.rect):
                    self.crocodile.danger = True
                    self.state = STATE_LOSE_CROC
                    return
                else:
                    self.crocodile.danger = False

        just_arrived = self.boat.update()
        if just_arrived:
            self.elder.side = self.boat.side
            self.elder.on_boat = False
            self.boat.unload()
            self._check_rule_violation()

        if self.state == STATE_PLAYING and self.timer.is_expired():
            self.state = STATE_LOSE_TIME

        if self.state == STATE_PLAYING and self._all_crossed():
            self._finish_with_win()

    def _check_rule_violation(self):
        """After each crossing, check both banks for forbidden unsupervised pairs."""
        for bank in ("left", "right"):
            names_on_bank = {
                e.name for e in self.entities
                if e.side == bank and not e.on_boat and e is not self.elder
            }
            elder_here = (self.elder.side == bank and not self.elder.on_boat)
            if elder_here:
                continue  # Elder supervising this bank -> safe
            pair = self.level.violates_rule(names_on_bank)
            if pair:
                self.violated_pair = pair
                self.state = STATE_LOSE_RULE
                return

    def _all_crossed(self):
        return all(e.side == "right" and not e.on_boat for e in self.entities)

    def _finish_with_win(self):
        self.state = STATE_WIN
        # Bonus scoring: more leftover seconds -> higher score
        self.score = self.timer.seconds_left() * 10

    # ------------------------------------------------------------------
    # Layout helper for drawing entities waiting on the banks
    # ------------------------------------------------------------------

    def layout_bank_entities(self):
        """Position entities (not on the boat) into a simple grid on their current bank."""
        left_count = 0
        right_count = 0
        cols = 3
        spacing = 70
        base_y = 420

        for e in self.entities:
            if e.on_boat:
                continue

            if e.side == "left":
                index = left_count
                left_count += 1
                origin_x = self.left_x
            else:
                index = right_count
                right_count += 1
                origin_x = self.right_x

            col = index % cols
            row = index // cols
            e.set_position(origin_x + col * spacing, base_y + row * spacing)
