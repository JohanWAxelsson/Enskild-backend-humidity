# Importerar datamodellen från models.py.
# Används för att ange vilken typ av mätning servicen ska hantera.
from models import HumidityMeasurement


# Serviceklassen ansvarar för hanteringen av luftfuktighetsmätningar.
class HumidityService:

    # Körs automatiskt när en instans av klassen skapas.
    def __init__(self):

        # Skapar en tom lista där alla mottagna och godkända
        # luftfuktighetsmätningar lagras i programmets minne.
        # En lista gör det möjligt att spara flera mätningar
        # och behålla ordningen som de tas emot i.
        self.measurements = []


    # Tar emot en mätning och sparar den i listan.
    # Visar att metoden förväntar sig ett
    # objekt av typen HumidityMeasurement.
    def save_measurement(self, measurement: HumidityMeasurement):

        # append() lägger till den nya mätningen sist i listan.
        # På så sätt behålls alla tidigare mätningar.
        self.measurements.append(measurement)

        # Returnerar den sparade mätningen till main.py,
        # som sedan skickar tillbaka den till klienten.
        return measurement


    # Hämtar den senast sparade luftfuktighetsmätningen.
    def get_latest_measurement(self):

        # Kontrollerar om listan är tom.
        # Om inga mätningar har sparats returneras None.
        if not self.measurements:
            return None

        # Returnerar det sista elementet i listan.
        # Index -1 betyder det senast tillagda elementet.
        return self.measurements[-1]


# Skapar en instans av HumidityService som används av API:et.
# Genom att skapa instansen här kan main.py importera och
# använda samma service och därmed samma lista med mätningar.
humidity_service = HumidityService()
