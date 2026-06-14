import csv
import os


class CSVLogger:

    def __init__(self):

        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

        data_dir = os.path.join(base_dir, "data")

        os.makedirs(data_dir, exist_ok=True)

        self.filename = os.path.join(data_dir, "vehicle_logs.csv")

        if not os.path.exists(self.filename):

            with open(self.filename, "w", newline="") as file:

                writer = csv.writer(file)

                writer.writerow([
                    "Timestamp",
                    "Latitude",
                    "Longitude",
                    "VehicleStatus",
                    "GeofenceStatus",
                    "TheftStatus"
                ])

    def save(
        self,
        timestamp,
        latitude,
        longitude,
        vehicle_status,
        geofence_status,
        theft_status
    ):

        with open(self.filename, "a", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                timestamp,
                latitude,
                longitude,
                vehicle_status,
                geofence_status,
                theft_status
            ])