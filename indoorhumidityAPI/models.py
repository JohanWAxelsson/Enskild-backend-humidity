
from pydantic import BaseModel, field_validator
from datetime import datetime
import math


class HumidityMeasurement(BaseModel):
    deviceId: str
    type: str
    location: str
    value: float
    unit: str
    timestamp: datetime

    @field_validator("deviceId")
    @classmethod
    def validate_device_id(cls, value):
        if value.strip() == "":
            raise ValueError("deviceId can inte vara tomt")
        return value

    @field_validator("value")
    @classmethod
    def validate_value(cls, value):
        if math.isfinite(value) == False:
            raise ValueError("Humidity måste vara ett ändligt tal")
        if value < 0 or value > 100:
            raise ValueError("Humidity måste vara mellan 0 och 100")
        return value

    @field_validator("unit")
    @classmethod
    def validate_unit(cls, value):
        if value != "%":
            raise ValueError("Unit måste vara %")
        return value

    @field_validator("type")
    @classmethod
    def validate_type(cls, value):
        if value != "humidity":
            raise ValueError("Type måste vara humidity")
        return value

    @field_validator("location")
    @classmethod
    def validate_location(cls, value):
        if value != "inside":
            raise ValueError("Location måste vara inside")
        return value

    @field_validator("timestamp")
    @classmethod
    def validate_timestamp_timezone(cls, value):
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("Timestamp måste inkludera timezone information")
        return value
