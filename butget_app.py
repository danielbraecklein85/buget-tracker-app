import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Budget Tracker", layout="centered")

# Titel
st.title("💰 Budget Tracker")
st.caption("Tagesaktuell • Einfach • Nutzerfreundlich")

# Aktuelles Datum
today = datetime.today().strftime("%d.%m.%Y")
st.write(f"📅 Heutiges Datum: *{today}*")

# Aktueller Kontostand (manuell eingeben)
kontostand = st.number_input("Aktueller Kontostand (€)", value=0.0, step=0.5)

# Info „zuletzt aktualisiert“
last_update = datetime.today().strftime("%d.%m.%Y %H:%M")
st.caption(f"Zuletzt manuell aktualisiert am: {last_update}")

# Einnahmen + Ausgaben
st.subheader("Einnahmen hinzufügen")
einnahmen = st.number_input("Nächste Einnahme (€)", value=0.0, step=0.5)
einnahmen_datum = st.date_input("Datum der nächsten Einnahme")

st.subheader("Ausgaben hinzufügen")
ausgabe = st.number_input("Nächste Ausgabe (€)", value=0.0, step=0.5)
ausgabe_datum = st.date_input("Datum der nächsten Ausgabe")

# Berechnung
restsaldo = kontostand + einnahmen - ausgabe
st.metric("📊 Restsaldo nach nächster Bewegung", f"{restsaldo:.2f} €")