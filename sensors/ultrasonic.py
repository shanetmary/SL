# assumptions:
# VCC → 5V
# GND → GND
# TRIG → GPIO 23
# ECHO → GPIO 24

import RPi.GPIO as GPIO
import time


class UltrasonicSensor:
    def __init__(self, trig_pin=23, echo_pin=24):
        self.trig = trig_pin
        self.echo = echo_pin

        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.trig, GPIO.OUT)
        GPIO.setup(self.echo, GPIO.IN)

        GPIO.output(self.trig, False)
        time.sleep(0.5)  # sensor settle time

    def get_distance(self):
        # Send 10 microsecond trigger pulse
        GPIO.output(self.trig, True)
        time.sleep(0.00001)
        GPIO.output(self.trig, False)

        start_time = time.time()
        timeout = start_time + 0.04  # 40ms timeout

        # Wait for echo to go HIGH
        while GPIO.input(self.echo) == 0:
            start_time = time.time()
            if start_time > timeout:
                return None  # timeout occurred

        stop_time = time.time()
        timeout = stop_time + 0.04  # reset timeout

        # Wait for echo to go LOW
        while GPIO.input(self.echo) == 1:
            stop_time = time.time()
            if stop_time > timeout:
                return None  # timeout occurred

        elapsed = stop_time - start_time

        # Convert time to distance (cm)
        distance = (elapsed * 34300) / 2

        return round(distance, 2)

    def cleanup(self):
        GPIO.cleanup([self.trig, self.echo])


# ---- standalone test ----
if __name__ == "__main__":
    sensor = UltrasonicSensor()

    try:
        while True:
            dist = sensor.get_distance()

            if dist is None:
                print("Ultrasonic timeout")
            else:
                print(f"Distance: {dist} cm")

            time.sleep(0.5)

    except KeyboardInterrupt:
        print("Stopping ultrasonic test")

    finally:
        sensor.cleanup()












































# # assumptions:
# # VCC → 5V
# # GND → GND
# # TRIG → GPIO 23
# # ECHO → GPIO 24

# import RPi.GPIO as GPIO
# import time


# class UltrasonicSensor:
#     def __init__(self, trig_pin=23, echo_pin=24):
#         self.trig = trig_pin
#         self.echo = echo_pin

#         GPIO.setmode(GPIO.BCM)
#         GPIO.setup(self.trig, GPIO.OUT)
#         GPIO.setup(self.echo, GPIO.IN)

#         GPIO.output(self.trig, False)
#         time.sleep(0.5)  # sensor settle time

#     def get_distance(self):
#         # Send 10us pulse
#         GPIO.output(self.trig, True)
#         time.sleep(0.00001)
#         GPIO.output(self.trig, False)

#         start_time = time.time()
#         stop_time = time.time()

#         # Wait for echo to go high
#         while GPIO.input(self.echo) == 0:
#             start_time = time.time()

#         # Wait for echo to go low
#         while GPIO.input(self.echo) == 1:
#             stop_time = time.time()

#         elapsed = stop_time - start_time

#         # convert time to distance
#         distance = (elapsed * 34300) / 2

#         return round(distance, 2)

#     def cleanup(self):
#         GPIO.cleanup([self.trig, self.echo])


# # ---- standalone test ----
# if __name__ == "__main__":
#     sensor = UltrasonicSensor()

#     try:
#         while True:
#             dist = sensor.get_distance()
#             print(f"Distance: {dist} cm")
#             time.sleep(0.5)

#     except KeyboardInterrupt:
#         print("Stopping ultrasonic test")

#     finally:
#         sensor.cleanup()
