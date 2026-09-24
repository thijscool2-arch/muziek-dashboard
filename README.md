# Muziekdashboard

## Wat moet je uploaden?

Alles in deze map:
- app.py: startbestand
- grafieken.py: grafiekfuncties
- requirements.txt: benodigde pakketten
- BRONNEN.md: bronvermelding
- data/: alle gegevens voor het dashboard

De exporthulpmiddelen en het notebook zijn niet nodig om de app te starten.

## GitHub

1. Maak een repository met de naam muziek-dashboard.
2. Kies Add file > Upload files.
3. Sleep de inhoud van deze map erin, inclusief de map data.
4. Kies Commit changes. app.py moet direct in de hoofdmap staan.

## Streamlit

1. Ga naar https://share.streamlit.io en meld je aan via GitHub.
2. Kies Create app en daarna Yup, I have an app.
3. Selecteer je repository, branch main en bestand app.py.
4. Kies bij Advanced settings Python 3.13.
5. Klik Deploy. De link die verschijnt is jouw online dashboard.

## Lokaal

Open een terminal in deze map en voer uit:

    python -m streamlit run app.py

Bij een oude weergave: stop de lokale app, start opnieuw en ververs de browser met Ctrl+F5.

## Documentatie

- https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository
- https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy
