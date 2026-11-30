import sys
sys.path.insert(0, "/desktop_companion_robot")

import time
import webserver

from unihiker_k10 import screen, pin, speaker, acce, button
from dfrobot_unihiker_expansion import UnihikerExpansion

from happy_expression import show as show_happy
from webserver_expression import show as show_webserver
from excited_expression import show as show_excited
from queasy_expression import show as show_queasy
from angry_expression import show as show_angry
from sleepy_expression import show as show_sleepy
from sleeping_expression import show as show_sleeping


# =========================================================
# DISPLAY
# =========================================================

BLACK = 0x000000

screen.init(dir=2)
screen.clear()
screen.show_bg(color=BLACK)
screen.set_width(width=1)


# =========================================================
# TOUCH
# =========================================================

touch = pin(8)


# =========================================================
# BUTTONS
# =========================================================

bt_a = button(button.a)
bt_b = button(button.b)

a_pressed = False
b_pressed = False

a_press_time = 0
b_press_time = 0

DRIVING_COMBO_WINDOW = 0.7


def button_a_pressed():
    global a_pressed, a_press_time
    a_pressed = True
    a_press_time = time.time()


def button_b_pressed():
    global b_pressed, b_press_time
    b_pressed = True
    b_press_time = time.time()


bt_a.event_pressed = button_a_pressed
bt_b.event_pressed = button_b_pressed


# =========================================================
# MOTORS
# =========================================================

expansion = UnihikerExpansion()
expansion.set_motor_period("MOTOR1_2", 255)


def stop_motors():
    expansion.set_motor_duty("MOTOR1_A", 0)
    expansion.set_motor_duty("MOTOR1_B", 0)
    expansion.set_motor_duty("MOTOR2_A", 0)
    expansion.set_motor_duty("MOTOR2_B", 0)


def forward(speed):
    expansion.set_motor_duty("MOTOR1_A", 0)
    expansion.set_motor_duty("MOTOR1_B", speed)
    expansion.set_motor_duty("MOTOR2_A", speed)
    expansion.set_motor_duty("MOTOR2_B", 0)


def backward(speed):
    expansion.set_motor_duty("MOTOR1_A", speed)
    expansion.set_motor_duty("MOTOR1_B", 0)
    expansion.set_motor_duty("MOTOR2_A", 0)
    expansion.set_motor_duty("MOTOR2_B", speed)


def turn_right(speed):
    expansion.set_motor_duty("MOTOR1_A", 0)
    expansion.set_motor_duty("MOTOR1_B", speed)
    expansion.set_motor_duty("MOTOR2_A", 0)
    expansion.set_motor_duty("MOTOR2_B", speed)


def turn_left(speed):
    expansion.set_motor_duty("MOTOR1_A", speed)
    expansion.set_motor_duty("MOTOR1_B", 0)
    expansion.set_motor_duty("MOTOR2_A", speed)
    expansion.set_motor_duty("MOTOR2_B", 0)


WALK_SPEED = 250


# =========================================================
# SHAKE DETECTION
# =========================================================

SHAKE_THRESHOLD = 250

# Required continuous shaking duration
SHAKE_DURATION = 2.0

# Allows brief gaps between individual movements
SHAKE_GAP_TOLERANCE = 0.5

# Prevents immediate retriggering
SHAKE_COOLDOWN = 3.0

baseline_x = acce.read_x()
baseline_y = acce.read_y()
baseline_z = acce.read_z()

shake_active_start = None
shake_last_active = 0
last_shake_time = 0

shake_escalation = 0
SHAKES_FOR_ANGER = 5


def reset_shake_detection():

    global baseline_x, baseline_y, baseline_z
    global shake_active_start, shake_last_active

    baseline_x = acce.read_x()
    baseline_y = acce.read_y()
    baseline_z = acce.read_z()

    shake_active_start = None
    shake_last_active = 0


# =========================================================
# INACTIVITY
# =========================================================

INACTIVITY_TIMEOUT = 30

last_activity_time = time.time()
sleepy_start_time = 0

state = "happy"


def reset_inactivity():

    global last_activity_time
    global sleepy_start_time
    global state

    last_activity_time = time.time()
    sleepy_start_time = 0
    state = "happy"


# =========================================================
# WIFI / WEB SETTINGS
# =========================================================

SSID = "CompanionRobot"

WEB_ADDRESS = "http://192.168.4.1"


driving_mode = False
remote_action = None
web_controller = webserver.WebServer(SSID)

# =========================================================
# START / STOP WIFI AND DRIVING
# =========================================================

def start_driving_mode():
    global driving_mode, remote_action
    if driving_mode:
        return

    stop_motors()
    remote_action = None
    print("Driving ON...")
    print("Network:", SSID)
    print("Page:", WEB_ADDRESS)

    web_controller.start()
    driving_mode = True
    show_webserver()


def stop_driving_mode():
    global driving_mode, remote_action
    if not driving_mode:
        return

    stop_motors()
    remote_action = None
    web_controller.stop()
    driving_mode = False

    print("Driving OFF...")
    reset_inactivity()
    reset_shake_detection()
    show_happy()
    print("Personality mode restored")


# =========================================================
# INITIALIZATION
# =========================================================

speaker.reinit()
speaker.play_sys_music(
    'desktop_companion_robot/init_sound.wav'
)

show_happy()

print("Robot ready")
print("Press A to activate the webserver")
print("Press B to deactivate the webserver")


# =========================================================
# MAIN LOOP
# =========================================================

while True:

    now = time.time()


    # =====================================================
    # BUTTON CONTROL: A starts, B stops; A+B is ignored
    # =====================================================

    if a_pressed and b_pressed:
        # A+B is deliberately ignored.
        a_pressed = False
        b_pressed = False

    elif a_pressed and time.time() - a_press_time >= DRIVING_COMBO_WINDOW:
        a_pressed = False
        if not driving_mode:
            start_driving_mode()
        # A does nothing when the webserver is already on.

    elif b_pressed and time.time() - b_press_time >= DRIVING_COMBO_WINDOW:
        b_pressed = False
        if driving_mode:
            stop_driving_mode()
        # B does nothing when the webserver is already off.


    # =====================================================
    # DRIVING MODE
    # =====================================================

    if driving_mode:
        remote_action = web_controller.poll()

        if remote_action == "forward":
            forward(WALK_SPEED)
        elif remote_action == "backward":
            backward(WALK_SPEED)
        elif remote_action == "left":
            turn_left(WALK_SPEED)
        elif remote_action == "right":
            turn_right(WALK_SPEED)
        else:
            stop_motors()

        time.sleep(0.01)
        continue


    # =====================================================
    # TOUCH
    # =====================================================

    if touch.read_digital() == 1:

        stop_motors()
        reset_inactivity()

        show_excited()
        time.sleep(1)

        show_happy()

        while touch.read_digital() == 1:
            time.sleep(0.05)

        reset_shake_detection()

        continue


    # =====================================================
    # ACCELEROMETER
    # =====================================================

    current_x = acce.read_x()
    current_y = acce.read_y()
    current_z = acce.read_z()

    dx = current_x - baseline_x
    dy = current_y - baseline_y
    dz = current_z - baseline_z

    movement = (
        dx * dx + dy * dy + dz * dz
    ) ** 0.5

    now = time.time()


    # =====================================================
    # SUSTAINED SHAKE DETECTION
    # =====================================================

    if movement > SHAKE_THRESHOLD:

        if shake_active_start is None:

            shake_active_start = now

            print("Shake activity started")

        shake_last_active = now

    else:

        # Slowly adapt the baseline when relatively still.
        baseline_x = baseline_x * 0.95 + current_x * 0.05
        baseline_y = baseline_y * 0.95 + current_y * 0.05
        baseline_z = baseline_z * 0.95 + current_z * 0.05

        # Allow short gaps during a sustained shake.
        if (
            shake_active_start is not None
            and now - shake_last_active
            > SHAKE_GAP_TOLERANCE
        ):

            shake_active_start = None
            shake_last_active = 0


    # =====================================================
    # CONFIRM LONG SHAKE
    # =====================================================

    if (
        shake_active_start is not None
        and now - shake_active_start >= SHAKE_DURATION
        and now - last_shake_time >= SHAKE_COOLDOWN
    ):

        print("LONG SHAKE DETECTED")

        last_shake_time = now

        shake_active_start = None
        shake_last_active = 0

        stop_motors()
        reset_inactivity()

        shake_escalation += 1

        print(
            "Shake escalation:",
            shake_escalation,
            "/",
            SHAKES_FOR_ANGER
        )

        if shake_escalation >= SHAKES_FOR_ANGER:

            shake_escalation = 0

            show_angry()
            time.sleep(2)

        else:

            show_queasy()
            time.sleep(3)

        show_happy()

        reset_shake_detection()

        continue


    # =====================================================
    # SLEEPY
    # =====================================================

    if (
        state == "happy"
        and now - last_activity_time
        >= INACTIVITY_TIMEOUT
    ):

        state = "sleepy"
        sleepy_start_time = time.time()

        show_sleepy()




    # =====================================================
    # SLEEPING
    # =====================================================

    if (
        state == "sleepy"
        and time.time() - sleepy_start_time
        >= INACTIVITY_TIMEOUT
    ):

        state = "sleeping"

        # Reset shake escalation upon sleeping.
        shake_escalation = 0

        stop_motors()
        show_sleeping()


    time.sleep(0.05)
