from pathlib import Path
import json

import pandas as pd
import plotly.express as px
import streamlit as st

from grafieken import (
    METINGEN, audio_data, dekking, plot_audio, plot_genre,
    plot_taak, plot_verdeling, samenvatting, selectie, voorbereiden,
)

st.set_page_config(page_title="Muziek en studeren", layout="wide")
st.title("Muziek en studeren")
st.write("Verken energie, stemming en ervaren studiemoeilijkheid. "
         "De grafieken laten samenhang zien, geen bewezen oorzaak en gevolg.")

map_dashboard = Path(__file__).resolve().parent
map_data = map_dashboard / "data"
try:
    # Volledige eindtabel uit het notebook, met de gekozen 24 kolommen.
    df = pd.read_csv(map_data / "dashboard_data.csv")
    # Hulptabel: welke mergerijen horen bij hetzelfde oorspronkelijke antwoord?
    herkomst = pd.read_csv(map_data / "grafiekdata.csv")
    controle_kolommen = [
        "track_id", "track_genre", "Studietaak", "Energieverschil",
        "Stemmingsverschil", "Moeilijkheid studie", "energy", "valence",
        "tempo", "danceability"
    ]
    pd.testing.assert_frame_equal(
        df[controle_kolommen], herkomst[controle_kolommen], check_dtype=False
    )
    data = voorbereiden(df, herkomst)
except (OSError, ValueError, KeyError, AssertionError):
    st.error("De databestanden ontbreken of horen niet bij dezelfde merge. "
             "Controleer of de bestanden in de map data bij dezelfde merge horen.")
    st.stop()

st.caption(f"Eindtabel na de merge: {len(df)} rijen en {len(df.columns)} kolommen.")

# Gebaseerd op de officiële Streamlit-documentatie; zie BRONNEN.md.
meting = st.selectbox("Wat wil je bekijken?", METINGEN)
minimum = st.slider("Minimumaantal geldige antwoorden per genre", 1, 20, 1)
toon_tabel = st.checkbox("Toon de gegevenstabel per genre", value=True)

if meting in ("Energieverschil", "Stemmingsverschil"):
    st.caption("Verschil = latere meting − beginmeting. Positief betekent hoger bij de latere meting.")
else:
    st.caption("Studiemoeilijkheid wordt weergegeven met de scores uit de vragenlijst.")
st.caption("Een deelnemer kan meerdere antwoorden hebben gegeven. "
           "n telt antwoorden, geen unieke deelnemers. Bij kleine aantallen zijn conclusies onzeker.")

st.subheader("Per genre")
sub = selectie(data, "track_genre", meting, minimum)
st.caption(dekking(data, sub))
st.caption("Elk antwoord telt eenmaal per genre. Een nummer met meerdere genres kan in meerdere groepen voorkomen.")
st.plotly_chart(plot_genre(data, meting, minimum), use_container_width=True)
if toon_tabel:
    st.dataframe(samenvatting(data, "track_genre", meting, minimum), hide_index=True)

st.subheader("Per studietaak")
st.caption("Het minimumfilter hierboven geldt alleen voor genres.")
st.caption(dekking(data, selectie(data, "Studietaak", meting)))
st.plotly_chart(plot_taak(data, meting), use_container_width=True)
st.plotly_chart(plot_taak(data, meting, box=True), use_container_width=True)

st.subheader("Audiokenmerken")
st.caption(dekking(data, audio_data(data, meting)))
st.caption("Bij meerdere gekoppelde tracks nemen we het gemiddelde per audiokenmerk "
           "over verschillende tracks. Ontbrekende kenmerken worden afzonderlijk behandeld.")
st.plotly_chart(plot_audio(data, meting), use_container_width=True)
st.caption("De lijn toont een verkennende lineaire trend. Door het kleine aantal antwoorden is de uitkomst onzeker.")

st.subheader("Alle beschikbare antwoorden")
st.caption(dekking(data, selectie(data, None, meting)))
st.plotly_chart(plot_verdeling(data, meting), use_container_width=True)

with st.expander("Dataframe na de merge en ontbrekende waarden"):
    st.dataframe(df, hide_index=True)
    missing = pd.DataFrame({
        "Aantal ontbrekend": df.isna().sum(),
        "Percentage ontbrekend": (df.isna().mean() * 100).round(1)
    }).sort_values("Aantal ontbrekend", ascending=False)
    st.dataframe(missing)

with st.expander("Methode en bronnen"):
    st.write("De oorspronkelijke data behouden alle dubbele rijen. Alleen voor grafieken telt een "
             "oorspronkelijk antwoord eenmaal mee, of eenmaal per genre. Ontbrekende waarden worden niet ingevuld.")
    st.markdown((map_dashboard / "BRONNEN.md").read_text(encoding="utf-8"))

st.divider()
st.header("Meer gegevens: de losse datasets")
st.write("Deze grafieken gebruiken de brondata zonder een match te vereisen. "
         "Ze beschrijven muziekkenmerken en voorkeuren, geen effect van muziek op stemming of energie.")
broninfo = json.loads((map_data / "broninfo.json").read_text(encoding="utf-8"))

st.subheader("Spotify: muziekkenmerken per genre")
spotify_genres = pd.read_csv(map_data / "spotify_genres.csv")
kenmerk = st.selectbox("Welk muziekkenmerk wil je vergelijken?",
                       ["energy", "valence", "tempo", "danceability"])
aantal_genres = st.slider("Aantal Spotify-genres met het hoogste gemiddelde", 5,
                          int(broninfo["spotify_genres"]), 15)
spotify_plot = (spotify_genres[spotify_genres["Kenmerk"] == kenmerk]
                .sort_values("Gemiddelde", ascending=False).head(aantal_genres)
                .sort_values("Gemiddelde"))
fig_spotify = px.bar(
    spotify_plot, x="Gemiddelde", y="Genre", orientation="h",
    hover_data={"Aantal": True, "Gemiddelde": ":.3f"},
    title=f"De {aantal_genres} genres met de hoogste gemiddelde {kenmerk}",
    labels={"Gemiddelde": f"Gemiddelde {kenmerk}", "Aantal": "Geldige Spotify-rijen"}
)
fig_spotify.update_layout(height=max(450, 25 * aantal_genres + 120))
st.caption(f"Gebaseerd op {broninfo['spotify_gebruikt']:,} Spotify-rijen in "
           f"{broninfo['spotify_genres']} genres. Dubbele bronrijen zijn behouden; "
           "het aantal rijen is niet hetzelfde als het aantal unieke nummers. "
           "Eén rij met een speelduur van nul is niet gebruikt. Beweeg over een balk voor n.")
st.plotly_chart(fig_spotify, use_container_width=True)

st.subheader("Studenten: dagelijkse muziekvoorkeur versus studievoorkeur")
voorkeuren = pd.read_csv(map_data / "studenten_voorkeuren.csv")
volgorde = (voorkeuren[voorkeuren["Context"] == "Tijdens studeren"]
            .sort_values("Gemiddelde", ascending=False)["Genre"].tolist())
fig_voorkeur = px.bar(
    voorkeuren, x="Gemiddelde", y="Genre", color="Context",
    orientation="h", barmode="group", category_orders={"Genre": volgorde},
    hover_data={"Aantal": True, "Gemiddelde": ":.2f"},
    labels={"Gemiddelde": "Gemiddelde voorkeursscore", "Aantal": "Geldige antwoorden"},
    title="Muziekvoorkeuren in twee situaties"
)
fig_voorkeur.update_layout(height=850)
st.caption(f"{broninfo['studenten']} studenten beoordeelden {broninfo['student_genres']} genres. "
           "Beide situaties zijn beoordeeld door dezelfde studenten; we tellen ze niet als twee groepen. "
           "Deze grafiek heeft geen Spotify-match nodig. De genre-indeling komt uit het codeboek van de vragenlijst.")
st.plotly_chart(fig_voorkeur, use_container_width=True)
