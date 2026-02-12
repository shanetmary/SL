# assumptions:
# MPU6050 connected via I2C
# VCC → 3.3V
# GND → GND
# SDA → GPIO 2
# SCL → GPIO 3
# smbus / smbus2
# (Raspberry Pi default I2C pins)


#depenedencies to be installed on pi ,,,
# sudo apt update
# sudo apt install python3-smbus i2c-tools

# If AD0 pin is HIGH, address becomes 0x69, but default is 0x68



import smbus2 as smbus
import time
import math


class MPU6050:
    def __init__(self, bus=1, address=0x68):
        self.bus = smbus.SMBus(bus)
        self.address = address

        # Wake up MPU6050 (it starts in sleep mode)
        self.bus.write_byte_data(self.address, 0x6B, 0)

    def read_raw_data(self, reg):
        high = self.bus.read_byte_data(self.address, reg)
        low = self.bus.read_byte_data(self.address, reg + 1)

        value = (high << 8) | low

        if value > 32768:
            value = value - 65536

        return value

    def get_tilt_angle(self):
        acc_x = self.read_raw_data(0x3B)
        acc_y = self.read_raw_data(0x3D)
        acc_z = self.read_raw_data(0x3F)

        ax = acc_x / 16384.0
        ay = acc_y / 16384.0
        az = acc_z / 16384.0

        pitch = math.degrees(math.atan2(ax, math.sqrt(ay*ay + az*az)))
        roll = math.degrees(math.atan2(ay, math.sqrt(ax*ax + az*az)))

        return round(pitch, 2), round(roll, 2)

    def cleanup(self):
        pass


# ---- standalone test ----
if __name__ == "__main__":
    mpu = MPU6050()

    try:
        while True:
            pitch, roll = mpu.get_tilt_angle()
            print(f"Pitch: {pitch}°, Roll: {roll}°")
            time.sleep(0.5)

    except KeyboardInterrupt:
        print("Stopping MPU6050 test")
