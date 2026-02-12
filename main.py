import RPi.GPIO as GPIO
import time
from gpss.gps import GPSBoundaryChecker, SAFE_LAT, SAFE_LON, BOUNDARY_RADIUS

# ---------------- PIN DEFINITIONS ----------------

MOTOR_ENABLE_PIN = 17
BUZZER_PIN = 27

# ---------------- GPIO SETUP ----------------

GPIO.setmode(GPIO.BCM)
GPIO.setup(MOTOR_ENABLE_PIN, GPIO.OUT)
GPIO.setup(BUZZER_PIN, GPIO.OUT)

# Safe default state
GPIO.output(MOTOR_ENABLE_PIN, GPIO.LOW)
GPIO.output(BUZZER_PIN, GPIO.LOW)

# ---------------- SYSTEM START INFO ----------------

print("=== Wheelchair GPS Boundary System ===")
print(f"Safe Zone Center: {SAFE_LAT}, {SAFE_LON}")
print(f"Boundary Radius: {BOUNDARY_RADIUS} meters")
print("Waiting for GPS signal...\n")

# ---------------- GPS CHECKER ----------------

gps_checker = GPSBoundaryChecker()

try:
    while True:
        if gps_checker.movement_allowed():
            GPIO.output(MOTOR_ENABLE_PIN, GPIO.HIGH)
            GPIO.output(BUZZER_PIN, GPIO.LOW)
        else:
            GPIO.output(MOTOR_ENABLE_PIN, GPIO.LOW)
            GPIO.output(BUZZER_PIN, GPIO.HIGH)

        time.sleep(1)  # Check once per second

except KeyboardInterrupt:
    print("\nShutting down safely.")

finally:
    GPIO.output(MOTOR_ENABLE_PIN, GPIO.LOW)
    GPIO.output(BUZZER_PIN, GPIO.LOW)
    GPIO.cleanup()




















































# # main.py

# import RPi.GPIO as GPIO
# import time
# from gpss.gps import GPSBoundaryChecker

# # ---------------- PIN DEFINITIONS ----------------

# MOTOR_ENABLE_PIN = 17
# BUZZER_PIN = 27

# # ---------------- GPIO SETUP ----------------

# GPIO.setmode(GPIO.BCM)
# GPIO.setup(MOTOR_ENABLE_PIN, GPIO.OUT)
# GPIO.setup(BUZZER_PIN, GPIO.OUT)

# # Safe default
# GPIO.output(MOTOR_ENABLE_PIN, GPIO.LOW)
# GPIO.output(BUZZER_PIN, GPIO.LOW)

# # ---------------- GPS CHECKER ----------------

# gps_checker = GPSBoundaryChecker()

# print("Wheelchair system started. GPS boundary enforcement active.")

# try:
#     while True:
#         if gps_checker.movement_allowed():
#             # Inside boundary → allow movement
#             GPIO.output(MOTOR_ENABLE_PIN, GPIO.HIGH)
#             GPIO.output(BUZZER_PIN, GPIO.LOW)
#         else:
#             # Outside boundary or gp
#             # s invalid → stop
#             GPIO.output(MOTOR_ENABLE_PIN, GPIO.LOW)
#             GPIO.output(BUZZER_PIN, GPIO.HIGH)

#         time.sleep(0.2)  # check 5 times per second

# except KeyboardInterrupt:
#     print("Shutting down safely.")

# finally:
#     GPIO.output(MOTOR_ENABLE_PIN, GPIO.LOW)
#     GPIO.output(BUZZER_PIN, GPIO.LOW)
#     GPIO.cleanup()
