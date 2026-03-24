from flask import Flask, render_template, request
import webview
import threading
import json
import time

app = Flask(__name__)

# 🔥 CARGAR BASE DE DATOS
with open("celulares.json") as f:
    celulares = json.load(f)

@app.route("/", methods=["GET", "POST"])
def home():
    resultado = ""

    if request.method == "POST":
        marca = request.form["marca"].lower()
        ram = int(request.form["ram"])
        almacenamiento = int(request.form["almacenamiento"])
        pantalla = float(request.form["pantalla"])
        camara = int(request.form["camara"])

        mejor_modelo = None
        mejor_puntaje = -1

        for c in celulares:
            puntaje = 0

            if c["marca"] == marca:
                puntaje += 3

            puntaje += max(0, 2 - abs(c["ram"] - ram))
            puntaje += max(0, 2 - abs(c["almacenamiento"] - almacenamiento) / 64)
            puntaje += max(0, 2 - abs(c["pantalla"] - pantalla))
            puntaje += max(0, 2 - abs(c["camara"] - camara) / 20)

            if puntaje > mejor_puntaje:
                mejor_puntaje = puntaje
                mejor_modelo = c["modelo"]

        porcentaje = round((mejor_puntaje / 11) * 100, 2)

        if porcentaje < 50:
            resultado = "❌ No se pudo identificar"
        else:
            resultado = f"📱 {mejor_modelo} | {porcentaje}%"

    return render_template("index.html", resultado=resultado)


def start_server():
    app.run(debug=False, use_reloader=False)


if __name__ == "__main__":
    t = threading.Thread(target=start_server)
    t.daemon = True
    t.start()

    time.sleep(2)

    webview.create_window(
        "📱 Detector PRO",
        "http://127.0.0.1:5000",
        width=400,
        height=600
    )

    webview.start()