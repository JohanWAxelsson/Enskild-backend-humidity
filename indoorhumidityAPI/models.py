
# BaseModel används för att skapa en datamodell med Pydantic.
# field_validator används för att skapa egna valideringsregler
# för specifika fält i modellen.
from pydantic import BaseModel, field_validator

# datetime används för att hantera och kontrollera datum och tid.
from datetime import datetime

# math används för att kontrollera att mätvärdet är ett ändligt tal.
# Det förhindrar exempelvis NaN och oändliga värden.
import math


# Definierar hur en luftfuktighetsmätning ska se ut.
# Genom att ärva från BaseModel får vi automatisk grundvalidering
# av datatyper och obligatoriska fält från Pydantic.
class HumidityMeasurement(BaseModel):

    # Definierar vilka uppgifter varje mätning måste innehålla.
    # Typangivelserna säkerställer att värdena har rätt datatyp.
    deviceId: str
    type: str
    location: str
    value: float
    unit: str
    timestamp: datetime


    # Validerar att enhetsidentifieraren inte är tom
    # eller enbart består av blanksteg.
    @field_validator("deviceId")
    @classmethod
    def validate_device_id(cls, value):

        # strip() tar bort blanksteg i början och slutet.
        # Om inget innehåll återstår avvisas värdet.
        if value.strip() == "":
            raise ValueError("deviceId can inte vara tomt")

        return value


    # Validerar att luftfuktighetsvärdet är giltigt.
    @field_validator("value")
    @classmethod
    def validate_value(cls, value):

        # Kontrollerar att värdet är ändligt.
        # Avvisar exempelvis NaN och infinity.
        if math.isfinite(value) == False:
            raise ValueError("Humidity måste vara ett ändligt tal")

        # Luftfuktighet ska ligga mellan 0 och 100 procent.
        # Värden utanför intervallet avvisas.
        if value < 0 or value > 100:
            raise ValueError("Humidity måste vara mellan 0 och 100")

        return value


    # Kontrollerar att rätt mätenhet används.
    @field_validator("unit")
    @classmethod
    def validate_unit(cls, value):

        # API:et hanterar luftfuktighet i procent (%).
        # Därför avvisas alla andra enheter.
        if value != "%":
            raise ValueError("Unit måste vara %")

        return value


    # Kontrollerar att mätningens typ är korrekt.
    @field_validator("type")
    @classmethod
    def validate_type(cls, value):

        # Säkerställer att API:et endast tar emot
        # mätningar av typen humidity.
        if value != "humidity":
            raise ValueError("Type måste vara humidity")

        return value


    # Kontrollerar giltig plats för mätningen.
    @field_validator("location")
    @classmethod
    def validate_location(cls, value):

        # API:et är utvecklat för inomhusmätningar.
        # Därför accepteras endast värdet inside.
        if value != "inside":
            raise ValueError("Location måste vara inside")

        return value


    # Validerar att tidsstämpeln innehåller tidszonsinformation.
    @field_validator("timestamp")
    @classmethod
    def validate_timestamp_timezone(cls, value):

        # tzinfo och utcoffset() kontrolleras för att säkerställa
        # att datumet och tiden har en angiven tidszon.
        # Detta minskar risken för oklarheter kring när mätningen gjordes.
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("Timestamp måste inkludera timezone information")

        return value
