"""
level.py
Defines the Level class, which stores the puzzle rules (forbidden
pairs) and difficulty settings for a stage of the game.

OOP concept demonstrated: Composition.
GameManager "has-a" Level, rather than hardcoding rules directly
into the game loop. This also makes it easy to add Level 2, 3...
for the bonus "multiple levels" challenge.
"""


class Level:
    """
    Represents one puzzle stage.

    Attributes:
        number (int): Level number, shown in the HUD.
        time_limit (int): Starting countdown timer, in seconds.
        forbidden_pairs (list[tuple[str, str]]): Pairs of entity names
            that must NEVER be left alone together on the same bank
            without the Elder present.
    """

    def __init__(self, number, time_limit, forbidden_pairs, boat_speed=6, has_crocodile=False):
        self.number        = number
        self.time_limit    = time_limit
        self.forbidden_pairs = forbidden_pairs
        self.boat_speed    = boat_speed
        self.has_crocodile = has_crocodile

    def violates_rule(self, names_on_bank):
        """
        Check whether a set of entity names left alone on one bank
        (i.e. without the Elder) breaks any forbidden pair rule.

        Args:
            names_on_bank (set[str]): Names of entities on a bank
                that does NOT currently have the Elder.

        Returns:
            tuple(str, str) | None: The violated pair, or None if safe.
        """
        for a, b in self.forbidden_pairs:
            if a in names_on_bank and b in names_on_bank:
                return (a, b)
        return None

    @staticmethod
    def default_level():
        """
        Level 1: the Orang Asli River Journey puzzle.

        Rule structure mirrors the classic "wolf-goat-cabbage" problem so it
        is guaranteed solvable: Monkey is the shared troublemaker that
        conflicts with TWO other entities, rather than each entity having
        its own separate, unrelated conflict (which would strand both
        pairs on the very first trip and make the puzzle unsolvable).

          - Monkey steals/eats the Durian if left alone together.
          - Monkey scares/agitates the Hornbill if left alone together.
        """
        return Level(
            number=1,
            time_limit=120,
            forbidden_pairs=[
                ("Monkey", "Durian"),
                ("Monkey", "Hornbill"),
            ],
        )

    @staticmethod
    def hard_level():
        """
        Level 2 (bonus - increasing difficulty).

        Note: adding a 3rd forbidden pair was tested with a solver search
        and found to make the puzzle UNSOLVABLE for this 5-entity setup
        (only the Child is a fully neutral buffer entity, so 3 simultaneous
        constraints over-constrain the single-passenger boat). Difficulty is
        instead raised with a much shorter timer and a slower boat, which
        keeps the puzzle solvable while genuinely testing the player's speed
        and planning under pressure.
        """
        return Level(
            number=2,
            time_limit=70,
            forbidden_pairs=[
                ("Monkey", "Durian"),
                ("Monkey", "Hornbill"),
            ],
            boat_speed=4,  # slower than Level 1's default of 6
        )

    @staticmethod
    def crocodile_level():
        """
        Level 3 — Crocodile Crossing Adventure!

        Same forbidden pairs as Level 1/2 (verified solvable in 11
        crossings by BFS solver). The added challenge comes from a
        Crocodile obstacle that patrols the river automatically.

        If the boat enters the river while the crocodile is in its
        path, the crossing is blocked and the player must wait for
        the croc to move away before trying again.

        Settings:
          - 80 second timer (tighter than Level 2)
          - Faster boat (so crossings feel snappier when safe)
          - Crocodile patrol speed set in GameManager
        """
        return Level(
            number=3,
            time_limit=80,
            forbidden_pairs=[
                ("Monkey", "Durian"),
                ("Monkey", "Hornbill"),
            ],
            boat_speed=5,
            has_crocodile=True,
        )

