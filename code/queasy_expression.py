
from unihiker_k10 import screen, rgb, speaker
import time
import math

BLACK = 0x000000
PURPLE = 0x685BFA
RGB_YELLOW = 0xFFFF00


def draw_spiral(cx, cy, radius, color, turns=2.5, thickness=3):
    steps = 300
    screen.set_width(width=thickness)

    for i in range(steps - 1):
        t1 = i / (steps - 1)
        t2 = (i + 1) / (steps - 1)

        r1 = radius * t1
        r2 = radius * t2

        a1 = -2 * math.pi * turns * t1
        a2 = -2 * math.pi * turns * t2

        x1 = cx + r1 * math.cos(a1)
        y1 = cy + r1 * math.sin(a1)

        x2 = cx + r2 * math.cos(a2)
        y2 = cy + r2 * math.sin(a2)

        screen.draw_line(
            x0=int(x1),
            y0=int(y1),
            x1=int(x2),
            y1=int(y2),
            color=color
        )


def draw_zigzag_mouth(cx, cy, width, amplitude, teeth, color, thickness=3):
    screen.set_width(width=thickness)

    half_width = width / 2
    segment_width = width / teeth
    points = []

    for i in range(teeth + 1):
        x = cx - half_width + i * segment_width

        if i == 0 or i == teeth:
            y = cy
        else:
            y = cy + amplitude if i % 2 else cy - amplitude

        points.append((int(x), int(y)))

    for i in range(len(points) - 1):
        screen.draw_line(
            x0=points[i][0],
            y0=points[i][1],
            x1=points[i + 1][0],
            y1=points[i + 1][1],
            color=color
        )


def show():
    screen.clear()
    screen.show_bg(color=BLACK)
    screen.set_width(width=1)

    draw_spiral(46, 160, 23, PURPLE, turns=2.5, thickness=3)
    draw_spiral(194, 160, 23, PURPLE, turns=2.5, thickness=3)

    draw_zigzag_mouth(
        cx=120,
        cy=197,
        width=48,
        amplitude=5,
        teeth=8,
        color=PURPLE,
        thickness=3
    )

    screen.show_draw()
    rgb.write(color=RGB_YELLOW)

    # Play song
    speaker.reinit()
    speaker.play_sys_music('desktop_companion_robot/queasy_sound.wav')
