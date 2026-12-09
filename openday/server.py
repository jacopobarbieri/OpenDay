from flask import Flask, render_template
import json
import os

app = Flask(__name__)

# Calcola il percorso esatto della cartella in cui si trova app.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
JSON_PATH = os.path.join(BASE_DIR, "dati.json")

@app.route("/")
def home():
    try:
        with open(JSON_PATH, "r", encoding="utf-8") as f:
            dati_da_mostrare = json.load(f)
    except Exception as e:
        print(f"ERRORE: {e}") # Controlla il terminale se vedi '--' sulla pagina
        dati_da_mostrare = {}
        
    return render_template("index.html", dati=dati_da_mostrare)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
