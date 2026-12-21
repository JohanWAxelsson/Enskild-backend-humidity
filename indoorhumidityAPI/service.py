from models import HumidityMeasurement

class HumidityService:
    def __init__(self):
        # Stores all received humidity measurements.
        self.measurements = []

    # Saves a new humidity measurement in the list.
    def save_measurement(self, measurement: HumidityMeasurement):
        self.measurements.append(measurement)
        return measurement

    # Retrieves the latest measurement from the list.
    def get_latest_measurement(self):
        if not self.measurements:
            return None

        return self.measurements[-1]

humidity_service = HumidityService()