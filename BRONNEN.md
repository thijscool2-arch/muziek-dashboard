Code opgesteld met hulp van Codex en aangepast aan de eigen kolommen en datasets.
De officiële documentatie is gebruikt om de grafieken en bediening te controleren:

- [Plotly: individuele punten per categorie](https://plotly.com/python/strip-charts/)
- [Plotly: foutbalken](https://plotly.com/python/error-bars/)
- [Streamlit: slider](https://docs.streamlit.io/develop/api-reference/widgets/st.slider)
- [Streamlit: checkbox](https://docs.streamlit.io/develop/api-reference/widgets/st.checkbox)
- [Streamlit: dropdown](https://docs.streamlit.io/develop/api-reference/widgets/st.selectbox)

De data komen uit de aangeleverde bestanden `dataset 1 case 2.zip` en
`dataset 3 case 2.xlsx`. Voeg voor de inlevering ook hun oorspronkelijke
publicatielinks/auteurs toe; die zijn niet uit de lokale bestandsnamen vast te stellen.

Kunnen uitleggen: de slider filtert genres op het aantal geldige antwoorden;
de dropdown wisselt de uitkomstmaat; de checkbox toont/verbergt de samenvatting.
Foutbalken tonen standaarddeviatie, geen betrouwbaarheidsinterval. Deelnemers
kunnen meerdere antwoorden hebben gegeven. Vergelijkingen zijn beschrijvend.

- [Plotly: lineaire trendlijnen](https://plotly.com/python/linear-fits/)
De trendlijn in grafiek 5 is een verkennende lineaire fit; bij weinig antwoorden is de lijn onzeker.

De extra grafieken gebruiken dataset 1 case 2.zip voor Spotify-kenmerken en
dataset 2 case 2.xlsx voor de muziekvoorkeuren van 98 studenten. Genrenamen van
de vragenlijst zijn uit index.xlsx gehaald. De twee contexten zijn herhaalde
beoordelingen door dezelfde mensen, geen 196 verschillende studenten.
Deze figuren gebruiken geen merge en doen geen uitspraak over een effect van
muziek op energie of stemming. Originele publicatielinks van de datasets moeten
nog worden aangevuld zodra ze beschikbaar zijn.
