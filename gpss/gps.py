import serial
import pynmea2
import math

# ---------------- CONFIG ----------------
# in m
SAFE_LAT = 12.889270
SAFE_LON = 77.459526
BOUNDARY_RADIUS = 20  

GPS_PORT = '/dev/serial0'   # change for tx/rx ....im not sure
GPS_BAUDRATE = 9600


# ---------------- GPS READER ----------------

class GPSReader:
    def __init__(self, port=GPS_PORT, baudrate=GPS_BAUDRATE):
        try:
            self.serial = serial.Serial(port, baudrate=baudrate, timeout=1)
            print("GPS module connected successfully.\n")
        except serial.SerialException:
            print("ERROR: GPS module not detected.")
            self.serial = None

    def get_coordinates(self):
        """
        Returns (latitude, longitude) if GPS fix is valid
        Returns None if GPS data is invalid or unavailable
        """

        if self.serial is None:
            return None

        line = self.serial.readline().decode('ascii', errors='ignore')

        if line.startswith('$GPGGA') or line.startswith('$GPRMC'):
            try:
                msg = pynmea2.parse(line)
                if msg.latitude and msg.longitude:
                    return msg.latitude, msg.longitude
            except pynmea2.ParseError:
                return None

        return None


# ---------------- DISTANCE CALCULATION ----------------

def haversine_distance(lat1, lon1, lat2, lon2):
    R = 6371000  

    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)

    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)

    a = math.sin(dphi / 2) ** 2 + \
        math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2

    return 2 * R * math.atan2(math.sqrt(a), math.sqrt(1 - a))


# ---------------- BOUNDARY CHECKER ----------------

class GPSBoundaryChecker:
    def __init__(self):
        self.gps = GPSReader()

    def movement_allowed(self):
        """
        Returns True  → wheelchair allowed to move
        Returns False → motor must be disabled
        """

        coords = self.gps.get_coordinates()

        # Fail-safe: no GPS fix → stop movement
        if coords is None:
            print("GPS Status: No valid fix → Movement BLOCKED\n")
            return False

        lat, lon = coords
        distance = haversine_distance(SAFE_LAT, SAFE_LON, lat, lon)

        print(f"Current Location: {lat:.6f}, {lon:.6f}")
        print(f"Distance from Safe Zone: {distance:.2f} meters")

        if distance <= BOUNDARY_RADIUS:
            print("System Status: INSIDE boundary → Movement ALLOWED\n")
            return True
        else:
            print("System Status: OUTSIDE boundary → Movement BLOCKED\n")
            return False

























































# import serial
# import pynmea2
# import math

# # ---------------- CONFIG ----------------
# #all in m
# SAFE_LAT = 12.889270
# SAFE_LON = 77.459526
# BOUNDARY_RADIUS = 20  

# GPS_PORT = '/dev/ttyUSB0'     # change acc to the port
# GPS_BAUDRATE = 9600

# # ---------------- GPS READER ----------------

# class GPSReader:
#     def __init__(self, port=GPS_PORT, baudrate=GPS_BAUDRATE):
#         self.serial = serial.Serial(port, baudrate=baudrate, timeout=1)

#     def get_coordinates(self):
#         """
#         Returns (latitude, longitude) if GPS fix is valid
#         Returns None if GPS data is invalid or unavailable
#         """
#         line = self.serial.readline().decode('ascii', errors='ignore')

#         if line.startswith('$GPGGA') or line.startswith('$GPRMC'):
#             try:
#                 msg = pynmea2.parse(line)
#                 if msg.latitude and msg.longitude:
#                     return msg.latitude, msg.longitude
#             except pynmea2.ParseError:
#                 return None

#         return None

# # ---------------- DISTANCE CALCULATION ----------------

# def haversine_distance(lat1, lon1, lat2, lon2):
#     R = 6371000  

#     phi1 = math.radians(lat1)
#     phi2 = math.radians(lat2)

#     dphi = math.radians(lat2 - lat1)
#     dlambda = math.radians(lon2 - lon1)

#     a = math.sin(dphi / 2) ** 2 + \
#         math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2

#     return 2 * R * math.atan2(math.sqrt(a), math.sqrt(1 - a))

# # ---------------- BOUNDARY CHECKER ----------------

# class GPSBoundaryChecker:
#     def __init__(self):
#         self.gps = GPSReader()

#     def movement_allowed(self):
#         """
#         Returns True  → wheelchair allowed to move
#         Returns False → motor must be disabled
#         """
#         coords = self.gps.get_coordinates()

#         # Fail-safe: no GPS fix → no movement
#         # conditions:
#         # No GPS fix
#         # GPS cable loose
#         # Indoor signal loss
#         if coords is None:
#             return False

#         lat, lon = coords
#         distance = haversine_distance(SAFE_LAT, SAFE_LON, lat, lon)

#         return distance <= BOUNDARY_RADIUS

















