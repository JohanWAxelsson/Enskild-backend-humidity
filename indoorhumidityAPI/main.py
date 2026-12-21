from fastapi import FastAPI, HTTPException
from models import HumidityMeasurement
from service import humidity_service

# Skapar själva API:et med FastAPI.
# Titeln används bland annat i API-dokumentationen (Swagger).
app = FastAPI(title="Inside Humidity API")


# POST-endpoint som tar emot en ny luftfuktighetsmätning.
# status_code=201 betyder att en ny mätning har skapats.
@app.post("/api/measurements/inside/humidity", status_code=201)
def receive_humidity(measurement: HumidityMeasurement):

    # FastAPI validerar först inkommande data mot modellen
    # HumidityMeasurement i models.py.
    # Om datan är giltig skickas den till servicen för lagring.
    saved_measurement = humidity_service.save_measurement(measurement)

    # Returnerar den sparade mätningen som svar till klienten.
    return saved_measurement


# GET-endpoint som hämtar den senast sparade luftfuktighetsmätningen.
@app.get("/api/measurements/inside/humidity/latest")
def get_latest_humidity():

    # Anropar servicen för att hämta den senaste mätningen
    # från listan där mätningarna lagras.
    measurement = humidity_service.get_latest_measurement()

    # Kontrollerar om det finns någon sparad mätning.
    # Om listan är tom returneras HTTP 404 (Not Found).
    if measurement is None:
        raise HTTPException(
            status_code=404,
            detail="Inga inside humidity mätningar inhämtade än"
        )

    # Om en mätning finns returneras den till klienten.
    # FastAPI omvandlar automatiskt modellen till JSON.
    return measurement