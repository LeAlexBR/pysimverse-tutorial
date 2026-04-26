# pysimverse is a program that lets you simulate drones easily.
from pysimverse import Drone
import time
from datetime import datetime
from pathlib import Path
import cv2

try:
    import keyboard
except ImportError:
    print("keyboard package is required. Import failed")
    raise SystemExit(1)


# RC values are kept in the drone range [-100, 100].
MIN_RC = -100
MAX_RC = 100
SPEED = 500
YAW_SPEED = 2


def clamp(value, lower=MIN_RC, upper=MAX_RC):
    return max(lower, min(upper, value))


def axis_from_keys(positive_key, negative_key, magnitude):
    value = 0
    if keyboard.is_pressed(positive_key):
        value += magnitude
    if keyboard.is_pressed(negative_key):
        value -= magnitude
    # Clamp keeps the axis command inside [-100, 100] so even if SPEED is large,
    # the value sent to the drone remains in the simulator's valid RC range.
    return clamp(value)


def main():
    drone = Drone()
    drone.connect()

    print("Keyboard controls:")
    print("  t = take off")
    print("  l = land")
    print("  z/s = forward/backward")
    print("  q/d = strafe left/right")
    print("  r/f = up/down")
    print("  left/right arrows = yaw")
    print("  i = take snapshot")
    print("  esc = exit")

    loop_delay = 0.05
    stream_enabled = False
    i_was_pressed = False
    snapshots_dir = Path("snapshots")
    snapshots_dir.mkdir(exist_ok=True)

    try:
        while True:
            if keyboard.is_pressed("esc"):
                break

            if keyboard.is_pressed("t") and not drone.is_flying:
                drone.take_off(40, 400)
                time.sleep(0.2)

            if keyboard.is_pressed("l") and drone.is_flying:
                drone.land()
                time.sleep(0.2)

            i_pressed = keyboard.is_pressed("i")
            if i_pressed and not i_was_pressed:
                if not stream_enabled:
                    drone.streamon()
                    stream_enabled = True
                    time.sleep(0.15)

                frame, is_success = drone.get_frame()
                if is_success and frame is not None:
                    snapshot_path = snapshots_dir / f"snapshot_{datetime.now().strftime('%Y%m%d_%H%M%S_%f')}.jpg"
                    cv2.imwrite(str(snapshot_path), frame)
                    print(f"Snapshot saved: {snapshot_path}")
                else:
                    print("Snapshot failed: no frame available")
            i_was_pressed = i_pressed

            left_right = axis_from_keys("d", "q", SPEED)
            forward_backward = axis_from_keys("z", "s", SPEED)
            up_down = axis_from_keys("r", "f", SPEED)
            yaw = axis_from_keys("right", "left", YAW_SPEED)

            if drone.is_flying:
                drone.send_rc_control(left_right, forward_backward, up_down, yaw)

            time.sleep(loop_delay)

    except KeyboardInterrupt:
        pass
    finally:
        if drone.is_flying:
            drone.land()
        if stream_enabled:
            drone.streamoff()


# This condition is true only when this file is run directly (not imported).
# In that case, it starts the control loop by calling main().
if __name__ == "__main__":
    main()