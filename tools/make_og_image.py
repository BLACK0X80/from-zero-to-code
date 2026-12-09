import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8")

SCALE = 5
W, H = 240, 126

BG = (26, 28, 44)
BG_SOFT = (35, 39, 65)
BORDER = (115, 239, 247)
ACCENT = (255, 205, 117)
GREEN = (124, 230, 156)
BLUE = (143, 208, 255)
PURPLE = (196, 181, 253)
INK = (244, 244, 244)
MUTED = (77, 90, 143)
DOT = (44, 48, 78)

canvas = Image.new("RGB", (W, H), BG)
draw = ImageDraw.Draw(canvas)


def rect(x0, y0, x1, y1, fill=None, outline=None):
    draw.rectangle([x0, y0, x1, y1], fill=fill, outline=outline)


rect(0, 0, W - 1, H - 1, outline=BORDER)
rect(2, 2, W - 3, H - 3, outline=MUTED)

for x in range(6, W - 6, 5):
    for y in range(6, H - 6, 5):
        if (x + y) % 20 == 0:
            draw.point((x, y), fill=DOT)

win_left, win_top, win_right, win_bottom = 12, 12, 116, 88
rect(win_left, win_top, win_right, win_bottom, fill=BG_SOFT, outline=BORDER)
rect(win_left + 1, win_top + 1, win_right - 1, win_top + 7, fill=BORDER)
for offset in (4, 8, 12):
    rect(win_left + offset, win_top + 3, win_left + offset + 1, win_top + 5, fill=BG)

code_rows = [
    (GREEN, 18, 20, 7),
    (BLUE, 24, 26, 5),
    (PURPLE, 18, 32, 12),
    (INK, 26, 38, 9),
    (ACCENT, 18, 44, 6),
    (MUTED, 30, 50, 8),
    (GREEN, 18, 56, 4),
    (BLUE, 24, 62, 11),
    (PURPLE, 18, 68, 7),
    (INK, 26, 74, 5),
]
for color, x, y, length in code_rows:
    rect(x, y, x + length * 5, y + 3, fill=color)

caret_x = 18 + 4 * 5 + 2
rect(caret_x, 56, caret_x + 1, 58, fill=ACCENT)

steps = 7
step_w = 10
step_h = 6
gap = 2
base_x = 124
base_y = 84
palette = (ACCENT, GREEN, BLUE, PURPLE, INK, ACCENT, GREEN)
for index in range(steps):
    x0 = base_x + index * (step_w + gap)
    y0 = base_y - index * step_h
    rect(x0, y0, x0 + step_w - 1, y0 + step_h - 1, fill=BG_SOFT, outline=BORDER)
    rect(x0 + 3, y0 + 2, x0 + 4, y0 + 3, fill=palette[index])
    if index:
        previous_x = base_x + (index - 1) * (step_w + gap) + step_w
        previous_y = base_y - (index - 1) * step_h
        rect(previous_x, previous_y + 2, x0 - 1, previous_y + 3, fill=MUTED)

flag_x = base_x + steps * (step_w + gap) + 3
flag_y = base_y - (steps - 1) * step_h
rect(flag_x, flag_y - 14, flag_x + 1, flag_y + step_h, fill=INK)
rect(flag_x + 2, flag_y - 14, flag_x + 12, flag_y - 7, fill=ACCENT)

node_y = 104
node_size = 12
nodes = [(26, GREEN), (56, BLUE), (86, PURPLE), (116, ACCENT), (146, INK)]
for x, color in nodes:
    rect(x, node_y, x + node_size - 1, node_y + node_size - 1, fill=color)
    rect(x + 4, node_y + 4, x + 5, node_y + 5, fill=BG)
for index in range(len(nodes) - 1):
    x0 = nodes[index][0] + node_size
    x1 = nodes[index + 1][0] - 2
    rect(x0, node_y + 5, x1, node_y + 6, fill=MUTED)

rect(170, 107, 176, 112, fill=MUTED)
rect(178, 107, 184, 112, fill=MUTED)

bar_x = 18
bar_y = 96
for index, color in enumerate((GREEN, GREEN, BLUE, BLUE, PURPLE, PURPLE, INK, INK, INK, MUTED)):
    rect(bar_x + index * 7, bar_y, bar_x + index * 7 + 5, bar_y + 3, fill=color)

large = canvas.resize((W * SCALE, H * SCALE), Image.NEAREST)

out = Path(__file__).resolve().parent.parent / "static" / "images" / "og-default.png"
out.parent.mkdir(parents=True, exist_ok=True)
large.save(out, optimize=True)
print("written", out, large.size)
