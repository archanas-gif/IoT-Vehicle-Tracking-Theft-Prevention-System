from math import radians, sin, cos, sqrt, atan2


class Geofence:

    def __init__(self):

        self.safe_latitude = 12.9716
        self.safe_longitude = 77.5946

        self.radius_km = 2

    def calculate_distance(self, lat, lon):

        earth_radius = 6371

        dlat = radians(lat - self.safe_latitude)
        dlon = radians(lon - self.safe_longitude)

        a = (
            sin(dlat / 2) ** 2
            + cos(radians(self.safe_latitude))
            * cos(radians(lat))
            * sin(dlon / 2) ** 2
        )

        c = 2 * atan2(sqrt(a), sqrt(1 - a))

        return earth_radius * c

    def check_geofence(self, lat, lon):

        distance = self.calculate_distance(lat, lon)

        if distance <= self.radius_km:
            return 1, "INSIDE"

        return 0, "OUTSIDE"