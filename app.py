from flask import Flask, render_template
import requests

app = Flask(__name__)

URL = "https://api.open-meteo.com/v1/forecast"
PARAMS = {
    "latitude": 48.8566,
    "longitude": 2.3522,
    "current": "temperature_2m,wind_speed_10m,weather_code",
    "timezone": "Europe/Paris",
}


CODES_METEO = {
    0: "Ciel dégagé",
    1: "Plutôt dégagé",
    2: "Partiellement nuageux",
    3: "Couvert",
    45: "Brouillard",
    51: "Bruine légère",
    61: "Pluie légère",
    63: "Pluie modérée",
    65: "Pluie forte",
    71: "Neige légère",
    80: "Averses",
    95: "Orage",
}


@app.route("/")
def accueil():
    try:

        reponse = requests.get(URL, params=PARAMS, timeout=10)
        donnees = reponse.json()
        actuel = donnees["current"]


        return render_template(
            "index.html",
            ville="Paris",
            temperature=actuel["temperature_2m"],
            vent=actuel["wind_speed_10m"],
            description=CODES_METEO.get(actuel["weather_code"], "Non précisé"),
            erreur=None,
        )
    except Exception:
        return render_template("index.html", erreur="Impossible de récupérer la météo.")


if __name__ == "__main__":
    app.run(debug=True)