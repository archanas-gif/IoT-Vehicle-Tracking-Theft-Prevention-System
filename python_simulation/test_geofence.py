from gps_simulator import GPSSimulator
from geofence import Geofence

gps = GPSSimulator()
geo = Geofence()

for i in range(10):

    lat, lon = gps.normal_movement()

    status_code, status_text = geo.check_geofence(lat, lon)

    print("\n----------------")
    print("Latitude :", lat)
    print("Longitude:", lon)
    print("Status   :", status_text)