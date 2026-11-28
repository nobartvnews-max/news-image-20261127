#!/usr/bin/env python3
# The World Signal – 27 November 2026
# Deterministic 1024x1024 PNG generator (Python 3.13 stdlib only)
# No network, no external fonts, no timestamps.

import os, json, struct, zlib
from math import sin, cos, pi

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
WIDTH = 1024
HEIGHT = 1024
OUTPUT_PATH = os.path.join(os.getenv('MAKEFUN_OUTPUT_DIR', '/output'), 'entry.png')

# Simple 5x7 bitmap font (uppercase, digits, few punctuation)
FONT = {
    'A': ["01110","10001","10001","11111","10001","10001","10001"],
    'B': ["11110","10001","10001","11110","10001","10001","11110"],
    'C': ["01111","10000","10000","10000","10000","10000","01111"],
    'D': ["11110","10001","10001","10001","10001","10001","11110"],
    'E': ["11111","10000","10000","11110","10000","10000","11111"],
    'F': ["11111","10000","10000","11110","10000","10000","10000"],
    'G': ["01111","10000","10000","10111","10001","10001","01110"],
    'H': ["10001","10001","10001","11111","10001","10001","10001"],
    'I': ["01110","00100","00100","00100","00100","00100","01110"],
    'J': ["00111","00010","00010","00010","10010","10010","01100"],
    'K': ["10001","10010","10100","11000","10100","10010","10001"],
    'L': ["10000","10000","10000","10000","10000","10000","11111"],
    'M': ["10001","11011","10101","10101","10001","10001","10001"],
    'N': ["10001","10001","11001","10101","10011","10001","10001"],
    'O': ["01110","10001","10001","10001","10001","10001","01110"],
    'P': ["11110","10001","10001","11110","10000","10000","10000"],
    'Q': ["01110","10001","10001","10001","10101","10010","01101"],
    'R': ["11110","10001","10001","11110","10100","10010","10001"],
    'S': ["01111","10000","10000","01110","00001","00001","11110"],
    'T': ["11111","00100","00100","00100","00100","00100","00100"],
    'U': ["10001","10001","10001","10001","10001","10001","01110"],
    'V': ["10001","10001","10001","10001","10001","01010","00100"],
    'W': ["10001","10001","10001","10101","10101","10101","01010"],
    'X': ["10001","01010","00100","00100","00100","01010","10001"],
    'Y': ["10001","01010","00100","00100","00100","00100","00100"],
    'Z': ["11111","00001","00010","00100","01000","10000","11111"],
    '0': ["01110","10001","10011","10101","11001","10001","01110"],
    '1': ["00100","01100","00100","00100","00100","00100","01110"],
    '2': ["01110","10001","00001","00010","00100","01000","11111"],
    '3': ["01110","10001","00001","00110","00001","10001","01110"],
    '4': ["00010","00110","01010","10010","11111","00010","00010"],
    '5': ["11111","10000","11110","00001","00001","10001","01110"],
    '6': ["00110","01000","10000","11110","10001","10001","01110"],
    '7': ["11111","00001","00010","00100","01000","01000","01000"],
    '8': ["01110","10001","10001","01110","10001","10001","01110"],
    '9': ["01110","10001","10001","01111","00001","00010","01100"],
    ':': ["00000","00100","00100","00000","00100","00100","00000"],
    '.': ["00000","00000","00000","00000","00000","00100","00100"],
    ',': ["00000","00000","00000","00000","00100","00100","01000"],
    '-': ["00000","00000","00000","11111","00000","00000","00000"],
    '/': ["00001","00010","00100","01000","10000","00000","00000"],
    ' ': ["00000","00000","00000","00000","00000","00000","00000"]
}

# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------

def set_pixel(buf, x, y, color):
    if 0 <= x < WIDTH and 0 <= y < HEIGHT:
        i = (y * WIDTH + x) * 4
        buf[i:i+4] = bytes(color)

def draw_rect(buf, x, y, w, h, color):
    for yy in range(y, y+h):
        for xx in range(x, x+w):
            set_pixel(buf, xx, yy, color)

def draw_text(buf, x, y, txt, color, scale=1):
    for ch in txt.upper():
        glyph = FONT.get(ch, FONT[' '])
        for gy, row in enumerate(glyph):
            for gx, bit in enumerate(row):
                if bit == '1':
                    for dy in range(scale):
                        for dx in range(scale):
                            set_pixel(buf, x + gx*scale + dx, y + gy*scale + dy, color)
        x += (5 * scale) + scale  # 1‑pixel spacing

# ---------------------------------------------------------------------------
# Build image buffer
# ---------------------------------------------------------------------------
buf = bytearray(WIDTH * HEIGHT * 4)
# Background – dark navy
draw_rect(buf, 0, 0, WIDTH, HEIGHT, (10, 15, 30, 255))

# Masthead – bold cyan, centered
masthead = "THE WORLD SIGNAL"
date_line = "FRIDAY 27 NOVEMBER 2026"
# Approximate centering by rough width estimate (5*scale*len)
draw_text(buf, 120, 40, masthead, (0, 255, 255, 255), scale=4)
draw_text(buf, 140, 200, date_line, (200, 200, 255, 255), scale=3)

# Simple signal‑globe – concentric circles + radial lines (no metadata)
cx, cy = WIDTH//2, HEIGHT//2 + 80
for r in range(80, 260, 40):
    for deg in range(0, 360, 5):
        rad = deg * pi / 180.0
        x = int(cx + r * cos(rad))
        y = int(cy + r * sin(rad))
        set_pixel(buf, x, y, (0, 200, 255, 255))
for deg in range(0, 360, 30):
    rad = deg * pi / 180.0
    x2 = int(cx + 260 * cos(rad))
    y2 = int(cy + 260 * sin(rad))
    steps = max(abs(x2-cx), abs(y2-cy))
    for i in range(steps+1):
        xi = int(cx + (x2-cx) * i / steps)
        yi = int(cy + (y2-cy) * i / steps)
        set_pixel(buf, xi, yi, (0, 180, 200, 255))

# Load fact register
with open('evidence/fact-register.json','r',encoding='utf-8') as f:
    facts = json.load(f)['facts']

# Layout: two columns, each card 460x120, margin 32
col_w = 460
col_h = 120
margin_x = 32
margin_y = 280  # start below masthead/date
cols = 2
for idx, fact in enumerate(facts[:14]):
    col = idx % cols
    row = idx // cols
    x0 = margin_x + col * (col_w + margin_x)
    y0 = margin_y + row * (col_h + margin_y//4)
    # Card background – subtle pastel per column
    bg = [(30,30,70,255), (35,30,65,255)][col]
    draw_rect(buf, x0, y0, col_w, col_h, bg)
    # Title (scale 3)
    title = fact['title'][:30]
    draw_text(buf, x0+10, y0+10, title, (255,255,200,255), scale=3)
    # Numeric callout – extract first number, show with a plus/minus if present
    import re
    m = re.search(r"[\+\-]?\d+[\d,\.]*", fact['summary'])
    if m:
        num = m.group(0)
        draw_text(buf, x0+10, y0+50, num, (255,200,200,255), scale=2)
    # Source tag – scale 2 for readability
    draw_text(buf, x0+10, y0+90, fact['source'], (200,255,200,255), scale=2)

# ---------------------------------------------------------------------------
# PNG encoding (no ancillary chunks, no timestamps)
# ---------------------------------------------------------------------------

def png_chunk(chunk_type, data):
    return struct.pack('!I', len(data)) + chunk_type + data + struct.pack('!I', zlib.crc32(chunk_type + data) & 0xffffffff)

png = b'\x89PNG\r\n\x1a\n'
# IHDR
ihdr = struct.pack('!IIBBBBB', WIDTH, HEIGHT, 8, 6, 0, 0, 0)
png += png_chunk(b'IHDR', ihdr)
# IDAT – scanlines with filter byte 0
row_bytes = WIDTH * 4
scanlines = []
for y in range(HEIGHT):
    start = y * row_bytes
    scanlines.append(b'\x00' + bytes(buf[start:start+row_bytes]))
compressed = zlib.compress(b''.join(scanlines), level=9)
png += png_chunk(b'IDAT', compressed)
# IEND
png += png_chunk(b'IEND', b'')

# Write output
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
with open(OUTPUT_PATH, 'wb') as out_f:
    out_f.write(png)
print('Generated', OUTPUT_PATH)
