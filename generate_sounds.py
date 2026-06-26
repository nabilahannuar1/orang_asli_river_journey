"""
generate_sounds.py
Generates WAV sound effects for the game using numpy.
Run this ONCE to create sounds in assets/sounds/.

Sounds generated:
  splash.wav   - boat crossing the river
  win.wav      - cheerful winning jingle
  lose.wav     - sad losing sound
  click.wav    - button click
  board.wav    - entity boards the boat
"""

import os
import struct
import wave
import math
import numpy as np

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "assets", "sounds")
os.makedirs(OUTPUT_DIR, exist_ok=True)

SAMPLE_RATE = 44100


def save_wav(filename, samples):
    """Save a numpy float32 array (-1 to 1) as a 16-bit mono WAV file."""
    path = os.path.join(OUTPUT_DIR, filename)
    int_samples = (samples * 32767).astype(np.int16)
    with wave.open(path, 'w') as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SAMPLE_RATE)
        f.writeframes(int_samples.tobytes())
    print(f"  Saved: {filename}")


def silence(duration):
    return np.zeros(int(SAMPLE_RATE * duration), dtype=np.float32)


def tone(freq, duration, volume=0.5, shape="sine"):
    t = np.linspace(0, duration, int(SAMPLE_RATE * duration), endpoint=False)
    if shape == "sine":
        wave_data = np.sin(2 * np.pi * freq * t)
    elif shape == "square":
        wave_data = np.sign(np.sin(2 * np.pi * freq * t))
    elif shape == "sawtooth":
        wave_data = 2 * (t * freq - np.floor(t * freq + 0.5))
    else:
        wave_data = np.sin(2 * np.pi * freq * t)
    return (wave_data * volume).astype(np.float32)


def fade(samples, fade_in=0.01, fade_out=0.05):
    """Apply fade in and fade out to avoid clicking."""
    result = samples.copy()
    fi = int(SAMPLE_RATE * fade_in)
    fo = int(SAMPLE_RATE * fade_out)
    if fi > 0:
        result[:fi] *= np.linspace(0, 1, fi)
    if fo > 0 and fo < len(result):
        result[-fo:] *= np.linspace(1, 0, fo)
    return result


def noise(duration, volume=0.3):
    return (np.random.uniform(-1, 1, int(SAMPLE_RATE * duration)) * volume).astype(np.float32)


# ── SPLASH (calming river crossing sound) ────────────────────────────────────
def make_splash():
    # Gentle layered ripples + soft stream noise + a small entry "plop"
    duration = 2.0
    t = np.linspace(0, duration, int(SAMPLE_RATE * duration), endpoint=False)

    # Layered gentle sine ripples at low harmonics
    ripple1 = 0.18 * np.sin(2 * np.pi * 180 * t)
    ripple2 = 0.12 * np.sin(2 * np.pi * 260 * t + 0.8)
    ripple3 = 0.08 * np.sin(2 * np.pi * 340 * t + 1.4)
    ripple4 = 0.06 * np.sin(2 * np.pi * 420 * t + 0.3)

    # Very soft low-pass filtered noise (calming stream ambience)
    raw_noise = np.random.uniform(-1, 1, len(t))
    kernel = np.ones(80) / 80
    soft_noise = np.convolve(raw_noise, kernel, mode="same") * 0.12

    # Gentle "plop" at the start — boat entering the water
    plop_dur = int(SAMPLE_RATE * 0.25)
    plop_t = np.linspace(0, 0.25, plop_dur)
    plop = 0.25 * np.sin(2 * np.pi * 220 * plop_t) * np.exp(-12 * plop_t)
    plop_full = np.zeros(len(t))
    plop_full[:plop_dur] = plop

    combined = ripple1 + ripple2 + ripple3 + ripple4 + soft_noise + plop_full

    # Smooth fade in and out
    fi = int(SAMPLE_RATE * 0.08)
    fo = int(SAMPLE_RATE * 0.40)
    combined[:fi]  *= np.linspace(0, 1, fi)
    combined[-fo:] *= np.linspace(1, 0, fo)

    return np.clip(combined, -1, 1).astype(np.float32)


# ── WIN (cheerful ascending jingle) ──────────────────────────────────────────
def make_win():
    # Ascending major chord arpeggio: C E G C (higher)
    notes = [261.63, 329.63, 392.00, 523.25, 659.25]
    parts = []
    for i, freq in enumerate(notes):
        t = tone(freq, 0.18, volume=0.5, shape="sine")
        t = fade(t, fade_in=0.01, fade_out=0.06)
        parts.append(t)
        parts.append(silence(0.04))
    # Final held chord
    chord = (
        tone(523.25, 0.6, volume=0.3) +
        tone(659.25, 0.6, volume=0.3) +
        tone(783.99, 0.6, volume=0.2)
    )
    chord = np.clip(chord, -1, 1)
    chord = fade(chord, fade_in=0.02, fade_out=0.2)
    parts.append(chord)
    combined = np.concatenate(parts)
    return combined.astype(np.float32)


# ── LOSE (descending sad sound) ───────────────────────────────────────────────
def make_lose():
    # Descending minor notes
    notes = [392.00, 349.23, 311.13, 261.63]
    parts = []
    for freq in notes:
        t = tone(freq, 0.25, volume=0.45, shape="sine")
        t = fade(t, fade_in=0.01, fade_out=0.08)
        parts.append(t)
        parts.append(silence(0.02))
    # Low rumble at the end
    rumble = tone(110, 0.5, volume=0.3, shape="sine")
    rumble = fade(rumble, fade_in=0.05, fade_out=0.3)
    parts.append(rumble)
    return np.concatenate(parts).astype(np.float32)


# ── CLICK (UI button click) ───────────────────────────────────────────────────
def make_click():
    # Short sharp tick
    t = tone(800, 0.05, volume=0.4, shape="sine")
    t2 = tone(600, 0.03, volume=0.2, shape="sine")
    t2 = np.pad(t2, (int(SAMPLE_RATE * 0.03), 0))
    combined = np.concatenate([t, t2[:max(0, int(SAMPLE_RATE*0.04)-len(t))]])
    combined = fade(combined, fade_in=0.002, fade_out=0.02)
    return combined.astype(np.float32)


# ── BOARD (entity boards the boat) ───────────────────────────────────────────
def make_board():
    # Soft "pop" sound
    t = tone(500, 0.08, volume=0.35, shape="sine")
    t2 = tone(750, 0.04, volume=0.2, shape="sine")
    combined = np.concatenate([t, t2])
    combined = fade(combined, fade_in=0.003, fade_out=0.04)
    return combined.astype(np.float32)




# ── MENU MUSIC (looping jungle background) ────────────────────────────────────
def make_menu_music():
    duration = 12.0
    t = np.linspace(0, duration, int(SAMPLE_RATE * duration), endpoint=False)

    # Pentatonic melody (tropical/jungle feel)
    melody_notes = [
        (261.63, 0.0, 0.5), (329.63, 0.5, 0.5), (392.00, 1.0, 0.5),
        (440.00, 1.5, 0.5), (523.25, 2.0, 1.0), (440.00, 3.0, 0.5),
        (392.00, 3.5, 0.5), (329.63, 4.0, 1.0), (261.63, 5.0, 0.5),
        (329.63, 5.5, 0.5), (392.00, 6.0, 0.5), (523.25, 6.5, 0.5),
        (440.00, 7.0, 1.0), (392.00, 8.0, 0.5), (329.63, 8.5, 0.5),
        (261.63, 9.0, 0.5), (329.63, 9.5, 0.5), (392.00, 10.0, 0.5),
        (523.25, 10.5, 0.5), (440.00, 11.0, 1.0),
    ]
    melody = np.zeros(len(t))
    for freq, start, dur in melody_notes:
        s = int(start * SAMPLE_RATE)
        e = min(int((start + dur) * SAMPLE_RATE), len(t))
        note_t = np.linspace(0, dur, e - s)
        note = 0.25 * np.sin(2 * np.pi * freq * note_t)
        note += 0.08 * np.sin(2 * np.pi * freq * 2 * note_t)
        fi, fo = int(0.02 * SAMPLE_RATE), int(0.08 * SAMPLE_RATE)
        env = np.ones(len(note_t))
        if fi < len(env): env[:fi] *= np.linspace(0, 1, fi)
        if fo < len(env): env[-fo:] *= np.linspace(1, 0, fo)
        melody[s:e] += note * env

    # Gentle bass
    bass_notes = [
        (130.81, 0.0, 2.0), (146.83, 2.0, 2.0), (164.81, 4.0, 2.0),
        (146.83, 6.0, 2.0), (130.81, 8.0, 2.0), (146.83, 10.0, 2.0),
    ]
    bass = np.zeros(len(t))
    for freq, start, dur in bass_notes:
        s = int(start * SAMPLE_RATE)
        e = min(int((start + dur) * SAMPLE_RATE), len(t))
        note_t = np.linspace(0, dur, e - s)
        note = 0.15 * np.sin(2 * np.pi * freq * note_t)
        fo = int(0.2 * SAMPLE_RATE)
        if fo < len(note): note[-fo:] *= np.linspace(1, 0, fo)
        bass[s:e] += note

    # Soft jungle percussion
    perc = np.zeros(len(t))
    for bt in [i * 0.5 for i in range(int(duration / 0.5))]:
        s = int(bt * SAMPLE_RATE)
        dur_s = int(0.08 * SAMPLE_RATE)
        if s + dur_s > len(perc): continue
        hit = np.convolve(np.random.uniform(-1, 1, dur_s), np.ones(20)/20, mode="same") * 0.12
        hit *= np.linspace(1, 0, dur_s) ** 2
        perc[s:s+dur_s] += hit

    combined = np.clip(melody + bass + perc, -1, 1)
    fi, fo = int(0.5 * SAMPLE_RATE), int(1.0 * SAMPLE_RATE)
    combined[:fi] *= np.linspace(0, 1, fi)
    combined[-fo:] *= np.linspace(1, 0, fo)
    return combined.astype(np.float32)

# ── GENERATE ALL ─────────────────────────────────────────────────────────────
print("Generating sound effects...")
save_wav("splash.wav", make_splash())
save_wav("win.wav",    make_win())
save_wav("lose.wav",   make_lose())
save_wav("click.wav",  make_click())
save_wav("board.wav",  make_board())
save_wav("menu_music.wav", make_menu_music())
print("\nAll sounds saved to assets/sounds/")
print("Now run:  python main.py")
