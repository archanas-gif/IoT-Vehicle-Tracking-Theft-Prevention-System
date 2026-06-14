from gps_simulator import GPSSimulator

gps = GPSSimulator()

for i in range(5):

    lat, lon = gps.normal_movement()

    print(f"\nLocation {i+1}")
    print("Latitude :", lat)
    print("Longitude:", lon)
    print("Maps Link:", gps.google_maps_link())