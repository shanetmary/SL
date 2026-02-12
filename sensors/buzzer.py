import RPi.GPIO as GPIO
import time

# GPIO 18 = physical pin 12

class Buzzer:
    def __init__(self, pin=18):
        self.pin = pin

        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.pin, GPIO.OUT)

        # Start with buzzer OFF
        GPIO.output(self.pin, GPIO.LOW)

    def on(self):
        GPIO.output(self.pin, GPIO.HIGH)

    def off(self):
        GPIO.output(self.pin, GPIO.LOW)

    def beep(self, duration=0.5):
        self.on()
        time.sleep(duration)
        self.off()

    def cleanup(self):
        GPIO.cleanup(self.pin)


# ---- standalone test ----
if __name__ == "__main__":
    buzzer = Buzzer(pin=18)

    try:
        print("Beeping buzzer...")
        buzzer.beep(1)
        time.sleep(1)
        buzzer.beep(0.5)
        time.sleep(1)
        buzzer.beep(0.2)

    except KeyboardInterrupt:
        pass

    finally:
        buzzer.cleanup()
        print("Buzzer test complete")
