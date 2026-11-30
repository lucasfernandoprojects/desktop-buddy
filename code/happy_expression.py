from unihiker_k10 import screen, rgb, speaker
import time
import math

BLACK = 0x000000
PURPLE = 0x685BFA
RGB_BLUE = 0x0000FF

# Draw a filled ellipse using horizontal lines
def draw_ellipse(cx, cy, rx, ry, color):
    for dy in range(-ry, ry + 1):
        # Ellipse equation
        ratio = 1 - (dy * dy) / (ry * ry)
        dx = int(rx * math.sqrt(ratio))

        screen.draw_line(
            x0=cx - dx,
            y0=cy + dy,
            x1=cx + dx,
            y1=cy + dy,
            color=color
        )


# Draw a filled crescent smile
def draw_smile(cx, cy, color):
    width = 48
    upper_curve = 10
    lower_curve = 18

    for y in range(lower_curve + 1):

        # Outer boundary (lower curve)
        outer = int((width / 2) * math.sqrt(1 - y / lower_curve))

        # Inner boundary (upper curve)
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


# Display the happy expression
def show():
    screen.clear()
    screen.show_bg(color=BLACK)
    screen.set_width(width=1)
    
    draw_ellipse(46, 160, 28, 40, PURPLE)
    draw_ellipse(194, 160, 28, 40, PURPLE)
    draw_smile(120, 197, PURPLE)

    screen.show_draw()
    rgb.write(color=RGB_BLUE)

    # Play song
    speaker.reinit()
    speaker.play_sys_music('desktop_companion_robot/happy_sound.wav')