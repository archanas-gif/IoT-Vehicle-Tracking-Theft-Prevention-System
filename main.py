import time
from datetime import datetime

from python_simulation.gps_simulator import GPSSimulator
from python_simulation.geofence import Geofence
from python_simulation.theft_detector import TheftDetector
from python_simulation.logger import CSVLogger
from python_simulation.thingspeak import ThingSpeakUploader


gps = GPSSimulator()
geofence = Geofence()
theft_detector = TheftDetector()
logger = CSVLogger()
uploader = ThingSpeakUploader()

print("\nVehicle Tracking System Started...\n")

for i in range(20):

    # Simulate movement
    lat, lon = gps.normal_movement()

    # Vehicle moving
    vehicle_status = 1

    # Check geofence
    geofence_status, geofence_text = geofence.check_geofence(
        lat,
        lon
    )

    # Check theft
    theft_status, theft_text = theft_detector.detect_theft(
        vehicle_status,
        geofence_status
    )

    # Current time
    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    # Save CSV
    logger.save(
        timestamp,
        lat,
        lon,
        vehicle_status,
        geofence_status,
        theft_status
    )

    # Upload ThingSpeak
    status_code = uploader.upload(
        lat,
        lon,
        vehicle_status,
        geofence_status,
        theft_status
    )

    print("=" * 50)
    print("Timestamp :", timestamp)
    print("Latitude  :", lat)
    print("Longitude :", lon)

    print("Vehicle Status : MOVING")

    print("Geofence Status:", geofence_text)

    print("Theft Status   :", theft_text)

    print("Google Maps:")
    print(f"https://maps.google.com/?q={lat},{lon}")

    print("ThingSpeak Status:", status_code)

    time.sleep(15)