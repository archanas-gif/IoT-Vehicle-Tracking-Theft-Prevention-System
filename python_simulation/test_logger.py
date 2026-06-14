from logger import CSVLogger

logger = CSVLogger()

logger.save(
    "2026-06-14 10:00:00",
    12.9716,
    77.5946,
    1,
    1,
    0
)

print("Data Saved")