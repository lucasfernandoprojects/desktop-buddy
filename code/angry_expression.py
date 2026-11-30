from unihiker_k10 import screen, rgb, speaker

BLACK = 0x000000
PURPLE = 0x685BFA
RGB_RED = 0xFF0000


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


def draw_scaled_shape(curves, color, target_cx, target_width, steps=40):
    contour = []

    for curve in curves:
        segment = bezier(*curve, steps=steps)

        if contour:
            segment = segment[1:]

        contour.extend(segment)

    min_x = min(p[0] for p in contour)
    max_x = max(p[0] for p in contour)
    original_width = max_x - min_x
    original_cx = (min_x + max_x) / 2

    scale_x = target_width / original_width

    scaled_points = [
        (
            int(target_cx + (x - original_cx) * scale_x),
            int(y)
        )
        for x, y in contour
    ]

    draw_filled_polygon(scaled_points, color)


# LEFT ANGRY EYE
left_eye = [
    ((23, 110), (28, 110), (40, 127), (76, 132)),
    ((76, 132), (79, 134), (77, 139), (74, 145)),
    ((74, 145), (64, 160), (50, 171), (34, 168)),
    ((34, 168), (20, 165), (13, 149), (13, 133)),
    ((13, 133), (13, 121), (17, 110), (23, 110))
]

# RIGHT ANGRY EYE
right_eye = [
    ((217, 110), (212, 110), (200, 127), (164, 132)),
    ((164, 132), (161, 134), (163, 139), (166, 145)),
    ((166, 145), (176, 160), (190, 171), (206, 168)),
    ((206, 168), (220, 165), (227, 149), (227, 133)),
    ((227, 133), (227, 121), (223, 110), (217, 110))
]

# ANGRY MOUTH
mouth = [
    ((90, 190), (95, 176), (108, 166), (120, 166)),
    ((120, 166), (132, 166), (145, 176), (150, 190)),
    ((150, 190), (158, 202), (155, 207), (144, 208)),
    ((144, 208), (130, 210), (110, 210), (96, 208)),
    ((96, 208), (85, 207), (82, 202), (90, 190))
]


def show():
    screen.clear()
    screen.show_bg(color=BLACK)
    screen.set_width(width=1)

    draw_scaled_shape(
        left_eye, PURPLE,
        target_cx=46, target_width=56
    )

    draw_scaled_shape(
        right_eye, PURPLE,
        target_cx=194, target_width=56
    )

    draw_scaled_shape(
        mouth, PURPLE,
        target_cx=120, target_width=48
    )

    screen.show_draw()
    rgb.write(color=RGB_RED)

    # Play song
    speaker.reinit()
    speaker.play_sys_music('desktop_companion_robot/angry_sound.wav')
