from thingspeak import ThingSpeakUploader

uploader = ThingSpeakUploader()

status = uploader.upload(
    latitude=12.9716,
    longitude=77.5946,
    vehicle_status=1,
    geofence_status=1,
    theft_status=0
)

print("Status Code:", status)