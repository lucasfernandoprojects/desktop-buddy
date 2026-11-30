from unihiker_k10 import screen, rgb, speaker
import time
import math

BLACK = 0x000000
PURPLE = 0x685BFA
RGB_GREEN = 0x00FF00

# Cubic Bezier curve interpolation
def bezier(p0, p1, p2, p3, steps=40):
    points = []

    for i in range(steps + 1):
        t = i / steps
        u = 1 - t

        x = (
            u**3 * p0[0]
            + 3 * u**2 * t * p1[0]
            + 3 * u * t**2 * p2[0]
            + t**3 * p3[0]
        )

        y = (
            u**3 * p0[1]
            + 3 * u**2 * t * p1[1]
            + 3 * u * t**2 * p2[1]
            + t**3 * p3[1]
        )

        points.append((x, y))

    return points


# Draw a filled polygon using horizontal scanlines
def draw_filled_polygon(points, color):
    min_y = int(min(p[1] for p in points))
    max_y = int(max(p[1] for p in points))

    for y in range(min_y, max_y + 1):
        intersections = []

        for i in range(len(points)):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % len(points)]

            if y1 == y2:
                continue

            if min(y1, y2) <= y < max(y1, y2):
                x = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
                intersections.append(x)

        intersections.sort()

        for i in range(0, len(intersections) - 1, 2):
            screen.draw_line(
                x0=int(intersections[i]),
                y0=y,
                x1=int(intersections[i + 1]),
                y1=y,
                color=color
            )


# Draw a smooth custom excited eye
def draw_excited_eye(cx, cy, width, height, color, mirror=False):

    # Eye contour defined by cubic Bezier segments
    curves = [
        ((10, 68), (12, 35), (31, 7), (51, 10)),
        ((51, 10), (77, 7), (96, 31), (100, 56)),
        ((100, 56), (103, 72), (101, 82), (94, 80)),
        ((94, 80), (79, 74), (65, 68), (51, 68)),
        ((51, 68), (34, 67), (20, 72), (12, 75)),
        ((12, 75), (5, 79), (7, 70), (10, 68))
    ]

    # Generate a smooth contour
    contour = []

    for curve in curves:
        segment = bezier(*curve, steps=8)

        # Avoid duplicating the connecting point
        if contour:
            segment = segment[1:]

        contour.extend(segment)

    # Scale contour to display size and position
    points = []

    for x, y in contour:
        sx = (x - 5) / 98 * width
        sy = (y - 7) / 76 * height

        if mirror:
            sx = width - sx

        points.append((
            int(cx - width / 2 + sx),
            int(cy - height / 2 + sy)
        ))

    draw_filled_polygon(points, color)


# Draw a filled crescent smile
def draw_smile(cx, cy, color):
    width = 48
    upper_curve = 10
    lower_curve = 18

    for y in range(lower_curve + 1):
        outer = int((width / 2) * math.sqrt(1 - y / lower_curve))

        if y < upper_curve:
            inner = int((width / 2) * math.sqrt(1 - y / upper_curve))

            screen.draw_line(
                x0=cx - outer, y0=cy + y,
                x1=cx - inner, y1=cy + y,
                color=color
            )

            screen.draw_line(
                x0=cx + inner, y0=cy + y,
                x1=cx + outer, y1=cy + y,
                color=color
            )
        else:
            screen.draw_line(
                x0=cx - outer, y0=cy + y,
                x1=cx + outer, y1=cy + y,
                color=color
            )


# Display the excited expression
def show():
    screen.clear()
    screen.show_bg(color=BLACK)
    screen.set_width(width=1)

    draw_excited_eye(46, 160, 56, 46, PURPLE)
    draw_excited_eye(194, 160, 56, 46, PURPLE, mirror=True)
    draw_smile(120, 197, PURPLE)

    screen.show_draw()
    rgb.write(color=RGB_GREEN)

    # Play song
    speaker.reinit()
    speaker.play_sys_music('desktop_companion_robot/excited_sound.wav')
