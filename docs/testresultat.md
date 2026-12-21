# Testresultat – Indoor Humidity API
## 1. Om testningen
Testningen har genomförts manuellt med hjälp av Postman
för att kontrollera funktionaliteten i Indoor Humidity API,
som är utvecklat i Python med FastAPI.
Testningen omfattade både POST- och GET-förfrågningar för
att säkerställa att API:et kan ta emot, validera, lagra
och hämta luftfuktighetsmätningar.
Även felhantering har testats för att kontrollera att
API:et avvisar ogiltiga värden och hanterar situationer
där ingen mätning finns sparad.
## 2. Testinformation
- **Testobjekt:** Indoor Humidity API
- **Programmeringsspråk:** Python
- **Ramverk:** FastAPI
- **Testverktyg:** Postman
- **Testmetod:** Manuell funktionstestning
- **Antal testfall:** 4
- **Testmiljö:** Lokal utvecklingsmiljö
## 3. Syfte
Syftet med testningen var att säkerställa att API:et
fungerar enligt de specificerade kraven.
Testningen skulle verifiera att giltiga
luftfuktighetsmätningar accepteras och kan hämtas,
samtidigt som ogiltiga mätvärden avvisas.
Ett ytterligare syfte var att kontrollera att API:et
returnerar korrekta HTTP-statuskoder beroende på
resultatet av en förfrågan.
## 4. Testresultat
Totalt genomfördes fyra testfall, varav två POST-tester
och två GET-tester.
### Sammanställning
| Resultat | Antal |
| --- | --- |
| Genomförda testfall | 4 |
| Godkända testfall | 4 |
| Underkända testfall | 0 |
| Ej genomförda testfall | 0 |
| Andel godkända testfall | 100 % |
Samtliga testfall gav de förväntade resultaten.
## 5. Statuskoder
Följande HTTP-statuskoder verifierades under testningen:
| HTTP-statuskod | Beskrivning |
| --- | --- |
| `200 OK` | API:et returnerade den senast sparade luftfuktighetsmätningen. |
| `201 Created` | API:et accepterade och sparade en giltig luftfuktighetsmätning. |
| `404 Not Found` | API:et returnerade ett fel när ingen luftfuktighetsmätning fanns sparad. |
| `422 Unprocessable Entity` | API:et avvisade en mätning med ett ogiltigt luftfuktighetsvärde som översteg det tillåtna intervallet. |
## 6. Förklaring av teststatus
| Status | Beskrivning |
| --- | --- |
| PASS – Godkänd | Testfallet gav det förväntade resultatet och API:et fungerade enligt kraven. |
| FAIL – Underkänd | Testfallet gav inte det förväntade resultatet eller API:et uppvisade ett felaktigt beteende. |
| NOT RUN – Ej genomförd | Testfallet har inte utförts och kan därför inte bedömas. |

Samtliga fyra testfall fick statusen godkänd eftersom
de faktiska HTTP-statuskoderna överensstämde med de
förväntade statuskoderna.
## 7. Sammanfattning och slutsats
Resultatet visar att Indoor Humidity API fungerar som
förväntat utifrån de fyra genomförda testfallen.
API:et kan ta emot och lagra giltiga luftfuktighetsmätningar
samt hämta den senast sparade mätningen.
Testningen visade även att API:ets validering och
felhantering fungerar för de testade scenarierna.
Ogiltiga mätvärden avvisas och om ingen mätning finns
tillgänglig returneras korrekt felkod.
Samtliga fyra testfall blev godkända och inga avvikelser
upptäcktes under testningen.
Slutsatsen är att API:ets grundläggande funktionalitet
fungerar enligt de krav som kontrollerades.
Testningen ger en positiv indikation på API:ets kvalitet,
men eftersom endast fyra testfall genomfördes kan
resultatet inte garantera att samtliga funktioner och
möjliga felsituationer fungerar korrekt.
