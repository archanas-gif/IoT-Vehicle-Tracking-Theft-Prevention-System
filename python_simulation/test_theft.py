from theft_detector import TheftDetector

detector = TheftDetector()

test_cases = [
    (1, 1),   # Moving + Inside
    (0, 1),   # Parked + Inside
    (1, 0),   # Moving + Outside
    (0, 0)    # Parked + Outside
]

for vehicle, geo in test_cases:

    theft_code, theft_status = detector.detect_theft(
        vehicle,
        geo
    )

    print("\nVehicle Status :", vehicle)
    print("Geofence Status:", geo)
    print("Result         :", theft_status)