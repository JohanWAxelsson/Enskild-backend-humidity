from fastapi import FastAPI, HTTPException
from models import HumidityMeasurement
from service import humidity_service

app = FastAPI(title="Inside Humidity API")



@app.post("/api/measurements/inside/humidity", status_code=201)
def receive_humidity(measurement: HumidityMeasurement):
    saved_measurement = humidity_service.save_measurement(measurement)
    return saved_measurement



@app.get("/api/measurements/inside/humidity/latest")
def get_latest_humidity():
    measurement = humidity_service.get_latest_measurement()

    if measurement is None:
        raise HTTPException(
            status_code=404,
            detail="Inga inside humidity mätningar inhämtade än"
        )

    return measurement
