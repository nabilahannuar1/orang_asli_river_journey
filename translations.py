"""
translations.py
Bilingual text dictionary (English / Bahasa Malaysia) for the
"Bilingual interface" bonus challenge.

OOP note: this is intentionally plain data (not a class) because it is
just a lookup table -- GameManager already owns the `language` state,
and main.py calls t(key, language) wherever UI text is drawn.
"""

TEXT = {
    "title": {
        "en": "Orang Asli River Journey",
        "ms": "Perjalanan Sungai Orang Asli",
    },
    "subtitle": {
        "en": "Guide your family safely across the flooded river",
        "ms": "Bantu keluarga anda menyeberangi sungai yang banjir",
    },
    "start": {
        "en": "Start Game",
        "ms": "Mula Permainan",
    },
    "instructions": {
        "en": "Instructions",
        "ms": "Arahan",
    },
    "exit": {
        "en": "Exit",
        "ms": "Keluar",
    },
    "language_button": {
        "en": "Bahasa: EN",
        "ms": "Bahasa: BM",
    },
    "level_1": {
        "en": "Level 1: Easy",
        "ms": "Tahap 1: Mudah",
    },
    "level_2": {
        "en": "Level 2: Hard",
        "ms": "Tahap 2: Sukar",
    },
    "how_to_play": {
        "en": "How to Play",
        "ms": "Cara Bermain",
    },
    "instr_line1": {
        "en": "Click an entity on the bank to board the sampan.",
        "ms": "Klik watak di tebing untuk menaiki sampan.",
    },
    "instr_line2": {
        "en": "Click 'Cross River' (or press SPACE) to row across.",
        "ms": "Klik 'Seberang Sungai' (atau tekan SPACE) untuk mendayung.",
    },
    "instr_line3": {
        "en": "The Tok Batin (Elder) always rows the boat.",
        "ms": "Tok Batin sentiasa mendayung sampan.",
    },
    "instr_line4": {
        "en": "The boat carries only ONE passenger at a time.",
        "ms": "Sampan hanya boleh membawa SATU penumpang setiap kali.",
    },
    "instr_rules_title": {
        "en": "Rules:",
        "ms": "Peraturan:",
    },
    "instr_rule1": {
        "en": "- Never leave the Monkey alone with the Durian.",
        "ms": "- Jangan tinggalkan Monyet bersendirian dengan Durian.",
    },
    "instr_rule2": {
        "en": "- Never leave the Monkey alone with the Hornbill.",
        "ms": "- Jangan tinggalkan Monyet bersendirian dengan Burung Enggang.",
    },
    "instr_rule3": {
        "en": "- The Child and Dog are safe with everyone.",
        "ms": "- Kanak-kanak dan Anjing selamat bersama sesiapa sahaja.",
    },
    "instr_footer": {
        "en": "Get everyone across before the timer runs out!",
        "ms": "Bawa semua orang menyeberang sebelum masa tamat!",
    },
    "instr_controls": {
        "en": "Press ESC to pause, R to restart.",
        "ms": "Tekan ESC untuk jeda, R untuk mula semula.",
    },
    "back": {
        "en": "Back",
        "ms": "Kembali",
    },
    "cross_river": {
        "en": "Cross River",
        "ms": "Seberang Sungai",
    },
    "pause": {
        "en": "Pause",
        "ms": "Jeda",
    },
    "resume": {
        "en": "Resume",
        "ms": "Sambung",
    },
    "main_menu": {
        "en": "Main Menu",
        "ms": "Menu Utama",
    },
    "restart": {
        "en": "Restart",
        "ms": "Mula Semula",
    },
    "paused": {
        "en": "Paused",
        "ms": "Dijeda",
    },
    "time_label": {
        "en": "Time",
        "ms": "Masa",
    },
    "level_label": {
        "en": "Level",
        "ms": "Tahap",
    },
    "win_message": {
        "en": "You made it across safely!",
        "ms": "Anda berjaya menyeberang dengan selamat!",
    },
    "lose_time_message": {
        "en": "Time's up! The flood arrived first.",
        "ms": "Masa tamat! Banjir tiba dahulu.",
    },
    "score_label": {
        "en": "Score",
        "ms": "Skor",
    },
    "time_left_label": {
        "en": "Time left",
        "ms": "Baki masa",
    },
}


def t(key, language):
    """Look up a translated string by key and language code ('en' or 'ms')."""
    entry = TEXT.get(key)
    if entry is None:
        return key  # fail loudly-ish in dev, but never crash the game
    return entry.get(language, entry.get("en", key))
