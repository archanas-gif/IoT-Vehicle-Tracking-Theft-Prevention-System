import requests


class ThingSpeakUploader:

    def __init__(self):

        self.api_key = "SZZ6LPQ2CSTT90L1"

    def upload(
        self,
        latitude,
        longitude,
        vehicle_status,
        geofence_status,
        theft_status
    ):

        url = "https://api.thingspeak.com/update"

        payload = {

            "api_key": self.api_key,

            "field1": latitude,
            "field2": longitude,
            "field3": vehicle_status,
            "field4": geofence_status,
            "field5": theft_status
        }

        response = requests.get(
            url,
            params=payload
        )

        return response.status_code