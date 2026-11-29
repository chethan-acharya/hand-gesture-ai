#!/usr/bin/env python3
"""
Real-Time Camera to ASCII Art - MATRIX GREEN EDITION
Uses shades of green only — like the Matrix!

Requirements:
    python -m pip install opencv-python

Usage:
    python camera_ascii.py

Controls:
    Q       - Quit
    +/-     - Resize width
    I       - Invert colors
    1-5     - Switch symbol sets
"""

import sys, os, time

def install(pkg):
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", pkg, "-q"])

try:
    import cv2
except ImportError:
    print("Installing opencv-python..."); install("opencv-python"); import cv2

try:
    import numpy as np
except ImportError:
    print("Installing numpy..."); install("numpy"); import numpy as np

# ── 8 shades of green from darkest to brightest (using 256-color ANSI) ────────
GREEN_SHADES = [
    "\033[38;5;22m",    # very dark green
    "\033[38;5;28m",    # dark green
    "\033[38;5;34m",    # medium dark green
    "\033[38;5;40m",    # medium green
    "\033[38;5;46m",    # pure bright green
    "\033[38;5;82m",    # yellow-green
    "\033[38;5;118m",   # light green
    "\033[38;5;156m",   # very light green (almost white-green)
]
RESET    = "\033[0m"
BG_BLACK = "\033[40m"

# ── Symbol Sets ───────────────────────────────────────────────────────────────
SYMBOL_SETS = {
    "1": ("Classic +/-",   ' .,-~+*=%#@'),
    "2": ("Matrix Style",  ' .\'`^",:;Il!i><~+_-?][}{1)(|/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$'),
    "3": ("Blocks",        ' ░▒▓█'),
    "4": ("Math & Shapes", ' .·∙○◦◌◍◎●∗×±∞≈∑∏△▲▽▼◇◆□■'),
    "5": ("Braille Dots",  ' ⠁⠂⠃⠄⠅⠆⠇⠈⠉⠊⠋⠌⠍⠎⠏⠐⠑⠒⠓⠔⠕⠖⠗⠘⠙⠚⠛⠜⠝⠞⠟⠠⠡⠢⠣⠤⠥⠦⠧⠨⠩⠪⠫⠬⠭⠮⠯⠰⠱⠲⠳⠴⠵⠶⠷⠸⠹⠺⠻⠼⠽⠾⠿'),
}

def brightness_to_green(brightness):
    """Map 0-255 brightness to one of 8 green shades."""
    idx = int(brightness / 255 * (len(GREEN_SHADES) - 1))
    return GREEN_SHADES[idx]

def frame_to_ascii(frame, width, chars, invert):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    h, w = gray.shape
    height = max(1, int(width * (h / w) * 0.45))
    resized = cv2.resize(gray, (width, height))
    if invert:
        resized = 255 - resized

    n = len(chars) - 1
    lines = []
    for row in resized:
        line = ""
        for px in row:
            ch    = chars[int(px / 255 * n)]
            color = brightness_to_green(int(px))
            line += f"{color}{ch}{RESET}"
        lines.append(line)
    return lines

def get_terminal_size():
    try:
        s = os.get_terminal_size()
        return s.columns, s.lines
    except:
        return 120, 40

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Could not open camera. Check webcam connection.")
        sys.exit(1)

    width    = 100
    invert   = False
    mode     = "2"
    fps_list = []

    # Black background, hide cursor, clear screen
    print(f"\033[?25l{BG_BLACK}\033[2J\033[H", end='', flush=True)

    try:
        while True:
            t0 = time.time()
            ret, frame = cap.read()
            if not ret: break
            frame = cv2.flip(frame, 1)

            term_w, term_h = get_terminal_size()
            w = min(width, term_w - 1)

            chars = SYMBOL_SETS[mode][1]
            lines = frame_to_ascii(frame, w, chars, invert)

            # FPS
            elapsed = time.time() - t0
            fps = 1.0 / elapsed if elapsed > 0 else 0
            fps_list = (fps_list + [fps])[-10:]
            avg_fps  = sum(fps_list) / len(fps_list)

            # Header in brightest green
            sym_name = SYMBOL_SETS[mode][0]
            header = (f"{GREEN_SHADES[7]}[ MATRIX CAM | Set:{mode} {sym_name} | "
                      f"W:{w} | FPS:{avg_fps:.1f} | "
                      f"Invert:{'ON' if invert else 'OFF'} | "
                      f"Q=quit  +/-=size  I=invert  1-5=symbols ]{RESET}")

            # Render
            print("\033[H", end='')
            print(header)
            output = '\n'.join(lines[:term_h - 3])
            print(output, flush=True)

            # Key handling
            key = cv2.waitKey(1) & 0xFF
            if   key == ord('q') or key == ord('Q'): break
            elif key == ord('+') or key == ord('='): width = min(width + 10, term_w - 1)
            elif key == ord('-') or key == ord('_'): width = max(width - 10, 20)
            elif key == ord('i') or key == ord('I'): invert = not invert
            elif key in [ord(str(n)) for n in range(1, 6)]:
                mode = chr(key)

    except KeyboardInterrupt:
        pass
    finally:
        cap.release()
        cv2.destroyAllWindows()
        print(f"\033[?25h\033[2J\033[H{RESET}", end='')
        print(f"{GREEN_SHADES[5]}✔  Done! Camera released.{RESET}\n")

if __name__ == "__main__":
    main()