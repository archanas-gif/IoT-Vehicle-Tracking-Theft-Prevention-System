import random


class GPSSimulator:

    def __init__(self):
        # Starting location (Bangalore)
        self.latitude = 12.9716
        self.longitude = 77.5946

    def normal_movement(self):
        """
        Simulates normal vehicle movement
        """

        self.latitude += random.uniform(0.0001, 0.0010)
        self.longitude += random.uniform(0.0001, 0.0010)

        return round(self.latitude, 6), round(self.longitude, 6)

    def parked_vehicle(self):
        """
        Vehicle remains parked
        """

        return round(self.latitude, 6), round(self.longitude, 6)

    def stolen_vehicle(self):
        """
        Simulates suspicious movement
        """

        self.latitude += random.uniform(0.01, 0.03)
        self.longitude += random.uniform(0.01, 0.03)

        return round(self.latitude, 6), round(self.longitude, 6)

    def google_maps_link(self):

        return f"https://maps.google.com/?q={self.latitude},{self.longitude}"