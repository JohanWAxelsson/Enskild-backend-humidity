
Indoor Humidity API

1. Om projektet

Indoor Humidity API är utvecklat i Python med FastAPI. Projektets syfte är att ta emot, validera, lagra och hämta mätningar av luftfuktighet inomhus.

API:et kan ta emot nya mätningar och hämta den senast registrerade mätningen.

2. Installation

För att köra projektet behöver du:

Python 3

Visual Studio Code eller annan kodredigerare

Postman för testning

Steg 1 – Klona projektet

git clone <DIN-GITHUB-REPOSITORY-URL>
cd <PROJEKTMAPP>

Steg 2 – Skapa virtuell miljö

python -m venv .venv

Aktivera miljön i Windows PowerShell:

.\.venv\Scripts\Activate.ps1

Steg 3 – Installera beroenden

Installera samtliga beroenden som anges i requirements.txt:

pip install -r requirements.txt

3. Starta API:et

Kontrollera att den virtuella miljön är aktiverad.

Gå in i mappen indoorhumidityAPI:

cd indoorhumidityAPI

Starta API:et:

uvicorn main:app --reload

API:et blir tillgängligt på:

http://127.0.0.1:8000

Interaktiv API-dokumentation finns på:

http://127.0.0.1:8000/docs

Stäng av API:et med CTRL + C.

4. Endpoints

POST /api/measurements/inside/humidity – Tar emot och sparar en ny luftfuktighetsmätning.

GET /api/measurements/inside/humidity/latest – Hämtar den senast sparade mätningen.

5. Projektets filer

Projekt/
│
├── indoorhumidityAPI/
│   ├── main.py
│   ├── models.py
│   └── service.py
│
├── README.md
└── requirements.txt

main.py: Innehåller FastAPI-applikationen och dess endpoints.

models.py: Definierar mätningens modell och validering.

service.py: Hanterar sparande och hämtning av mätningar.

.venv: Innehåller projektets virtuella Python-miljö.

requirements.txt: Innehåller projektets beroenden.

README.md: Projektbeskrivning och instruktioner.

6. Kontroller av informationen

För att en mätning ska kunna sparas måste följande krav uppfyllas:

deviceId: Får inte vara tomt eller enbart innehålla blanksteg.

type: Måste vara humidity.

location: Måste vara inside.

value: Måste vara ett numeriskt värde mellan 0 och 100.

unit: Måste vara %.

timestamp: Måste ha ett giltigt tidsformat och innehålla tidszon.

Om informationen inte uppfyller kraven avvisas mätningen.

7. HTTP-statuskoder

200 OK: Mätningen har hämtats.

201 Created: Mätningen har sparats.

404 Not Found: Ingen mätning kunde hittas.

422 Unprocessable Entity: Informationen uppfyller inte valideringskraven.

8. Testresultat

API:et har testats manuellt med Postman. Totalt genomfördes fyra testfall.

Genomförda testfall

Testfall 1 – Giltig mätning (POST)

Förväntad statuskod: 201

Faktisk statuskod: 201

Resultat: Godkänd

Testfall 2 – Ogiltigt mätvärde, 150 % (POST)

Förväntad statuskod: 422

Faktisk statuskod: 422

Resultat: Godkänd

Testfall 3 – Hämta senaste mätningen (GET)

Förväntad statuskod: 200

Faktisk statuskod: 200

Resultat: Godkänd

Testfall 4 – Hämta när ingen mätning finns (GET)

Förväntad statuskod: 404

Faktisk statuskod: 404

Resultat: Godkänd

Testgenomförande

POST: En giltig mätning skickades in och därefter testades ett ogiltigt mätvärde på 150 %.

GET: Den senaste sparade mätningen hämtades. Därefter startades API:et om utan att någon ny mätning skickades in för att kontrollera att 404 returnerades.

Sammanfattning

Genomförda testfall: 4

Godkända: 4

Underkända: 0

Samtliga testfall gav förväntade resultat.

9. Lagring

Projektet använder ingen databas. Mätningarna sparas i en lista i programmets minne medan API:et är igång.

Det innebär att:

Mätningarna finns tillgängliga under tiden API:et körs.

Den senast sparade mätningen kan hämtas via GET.

Alla mätningar försvinner när API:et stängs av eller startas om.

Ingen permanent lagring används.

10. AI-användning