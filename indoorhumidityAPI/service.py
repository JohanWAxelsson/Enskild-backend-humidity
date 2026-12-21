from models import HumidityMeasurement


class HumidityService:
    def __init__(self):
        self.latest_measurement = None

    def save_measurement(self, measurement: HumidityMeasurement):
        self.latest_measurement = measurement
        return self.latest_measurement

    def get_latest_measurement(self):
        return self.latest_measurement


humidity_service = HumidityService()
