from unihiker_k10 import screen, rgb, speaker
import time

BLACK = 0x000000
PURPLE = 0x685BFA
RGB_WHITE = 0xFFFFFF


# Cubic Bezier interpolation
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


# Draw smooth shape composed of Bezier segments
def draw_curved_shape(curves, color, steps=40):
    contour = []

    for curve in curves:
        segment = bezier(*curve, steps=steps)

        if contour:
            segment = segment[1:]

        contour.extend(segment)

    draw_filled_polygon(contour, color)


# Draw sleeping eye
def draw_sleeping_eye(cx, cy, color, mirror=False):

    curves = [
        ((0, 0), (0, 12), (3, 25), (12, 34)),
        ((12, 34), (17, 38), (23, 40), (28, 40)),
        ((28, 40), (33, 40), (39, 38), (44, 34)),
        ((44, 34), (53, 25), (56, 12), (56, 0)),
        ((56, 0), (48, 0), (44, 0), (44, 12)),
        ((44, 12), (44, 22), (37, 28), (28, 28)),
        ((28, 28), (19, 28), (12, 22), (12, 12)),
        ((12, 12), (12, 0), (8, 0), (0, 0))
    ]

    contour = []

    for curve in curves:
        segment = bezier(*curve, steps=40)

        if contour:
            segment = segment[1:]

        contour.extend(segment)

    points = []

    for x, y in contour:
        if mirror:
            x = 56 - x

        points.append((
            int(cx - 28 + x),
            int(cy - 20 + y)
        ))

    draw_filled_polygon(points, color)


# Draw sleeping mouth
def draw_sleepy_mouth(cx, cy, color):

    curves = [
        ((4, 0), (12, -1), (36, -1), (44, 0)),
        ((44, 0), (48, 0), (48, 7), (44, 7)),
        ((44, 7), (36, 8), (12, 8), (4, 7)),
        ((4, 7), (0, 7), (0, 0), (4, 0))
    ]

    contour = []

    for curve in curves:
        segment = bezier(*curve, steps=40)

        if contour:
            segment = segment[1:]

        contour.extend(segment)

    points = [
        (int(cx - 24 + x), int(cy + y))
        for x, y in contour
    ]

    draw_filled_polygon(points, color)


# Display sleeping expression
def show():
    screen.clear()
    screen.show_bg(color=BLACK)
    screen.set_width(width=1)

    draw_sleeping_eye(46, 160, PURPLE)
    draw_sleeping_eye(194, 160, PURPLE, mirror=True)
    draw_sleepy_mouth(120, 197, PURPLE)
    screen.show_draw()

    # RGB LED
    rgb.write(color=RGB_WHITE)

    # Play song
    speaker.reinit()
    speaker.play_sys_music('desktop_companion_robot/sleeping_sound.wav')
