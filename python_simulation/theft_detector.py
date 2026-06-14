class TheftDetector:

    def __init__(self):
        pass

    def detect_theft(self, vehicle_status, geofence_status):

        """
        vehicle_status:
            1 = Moving
            0 = Parked

        geofence_status:
            1 = Inside
            0 = Outside
        """

        if vehicle_status == 1 and geofence_status == 0:
            return 1, "THEFT DETECTED"

        return 0, "SAFE"