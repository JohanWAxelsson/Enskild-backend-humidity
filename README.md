# Indoor Humidity API

## 1. Om projektet

Indoor Humidity API är utvecklat i Python med FastAPI. Projektets syfte är att ta emot, validera, lagra och hämta mätningar av luftfuktighet inomhus.

API:et kan ta emot nya mätningar och hämta den senast registrerade mätningen.

## 2. Installation

För att köra projektet behöver du:

- Python 3
- Visual Studio Code eller annan kodredigerare
- Postman för testning

### Steg 1 – Klona projektet

```bash
git clone <https://github.com/JohanWAxelsson/Enskild-backend-humidity.git>
cd <Enskild-backend-humidity>
```

### Steg 2 – Skapa virtuell miljö

```bash
python -m venv .venv
```

Aktivera miljön i Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Steg 3 – Installera beroenden

```bash
pip install -r requirements.txt
```

## 3. Starta API:et

Kontrollera att den virtuella miljön är aktiverad.

Gå in i mappen `indoorhumidityAPI`:

```bash
cd indoorhumidityAPI
```

Starta API:et:

```bash
uvicorn main:app --reload
```

API:et blir tillgängligt på:

[http://127.0.0.1:8000](http://127.0.0.1:8000)

Interaktiv API-dokumentation finns på:

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

Stäng av API:et med `CTRL + C`.

## 4. Endpoints

| Metod | Endpoint | Beskrivning |
|---|---|---|
| POST | `/api/measurements/inside/humidity` | Tar emot och sparar en ny luftfuktighetsmätning. |
| GET | `/api/measurements/inside/humidity/latest` | Hämtar den senast sparade mätningen. |

## 5. Projektets filer

Projektstrukturen ser ut så här:

```text
Projekt/
│
├── indoorhumidityAPI/
│   ├── main.py
│   ├── models.py
│   └── service.py
│
├── README.md
└── requirements.txt
```

### Filbeskrivning

- **main.py:** Innehåller FastAPI-applikationen och dess endpoints.
- **models.py:** Definierar mätningens modell och validering.
- **service.py:** Hanterar sparande och hämtning av mätningar.
- **.venv:** Innehåller projektets virtuella Python-miljö.
- **requirements.txt:** Innehåller projektets beroenden.
- **README.md:** Projektbeskrivning och instruktioner.

## 6. Kontroller av informationen

För att en mätning ska kunna sparas måste följande krav uppfyllas:

| Fält | Valideringskrav |
|---|---|
| `deviceId` | Får inte vara tomt eller enbart innehålla blanksteg. |
| `type` | Måste vara `humidity`. |
| `location` | Måste vara `inside`. |
| `value` | Måste vara ett numeriskt värde mellan 0 och 100. |
| `unit` | Måste vara `%`. |
| `timestamp` | Måste ha ett giltigt tidsformat och innehålla tidszon. |

Om informationen inte uppfyller kraven avvisas mätningen.

## 7. HTTP-statuskoder

| Statuskod | Betydelse |
|---|---|
| `200 OK` | Mätningen har hämtats. |
| `201 Created` | Mätningen har sparats. |
| `404 Not Found` | Ingen mätning kunde hittas. |
| `422 Unprocessable Entity` | Informationen uppfyller inte valideringskraven. |

## 8. Testresultat

API:et har testats manuellt med Postman. Totalt genomfördes fyra testfall.

### Genomförda testfall

| Testfall | Beskrivning | Förväntad statuskod | Faktisk statuskod | Resultat |
|---|---|---|---|---|
| 1 | Giltig mätning (POST) | 201 | 201 | Godkänd |
| 2 | Ogiltigt mätvärde, 150 % (POST) | 422 | 422 | Godkänd |
| 3 | Hämta senaste mätningen (GET) | 200 | 200 | Godkänd |
| 4 | Hämta när ingen mätning finns (GET) | 404 | 404 | Godkänd |


### Sammanfattning

| Testresultat | Antal |
|---|---:|
| Genomförda testfall | 4 |
| Godkända | 4 |
| Underkända | 0 |

Samtliga testfall gav förväntade resultat.

## 9. Lagring

Projektet använder ingen databas. Mätningarna sparas i en lista i programmets minne medan API:et är igång.

Det innebär att:

- Mätningarna finns tillgängliga under tiden API:et körs.
- Den senast sparade mätningen kan hämtas via GET.
- Alla mätningar försvinner när API:et stängs av eller startas om.
- Ingen permanent lagring används.

## 10. AI-användning

AI har använts som stöd under utvecklingen av projektet. Det har bland annat använts för att skapa och formatera projektdokumentationen i Markdown, så att den blir tydlig och lättläst.

AI har även använts som hjälp vid felsökning under programmeringsarbetet, exempelvis för att identifiera fel, förstå felmeddelanden och hitta lösningar på problem som uppstod under utvecklingen.

AI har fungerat som ett stöd i arbetet, medan kod och implementation har granskats och testats under projektets gång.