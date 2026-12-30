from flask import Flask, render_template, request, url_for, redirect
import random

def obtener_resultado_random():
    numero_random = random.choice([1, 2, 3])
    return numero_random

app = Flask(__name__)

partidas_ganadas = 0
partidas_empatadas = 0
partidas_perdidas = 0

@app.route('/')
def inicio():
    return render_template("inicio.html", partidas_ganadas=partidas_ganadas, partidas_empatadas=partidas_empatadas, partidas_perdidas=partidas_perdidas)

@app.route("/jugar_de_nuevo", methods=["POST"])
def jugar():
    return redirect(url_for("index"))

@app.route("/index_html")
def index():
    return render_template("index.html")

@app.route("/iniciar_flujo", methods=["POST"])
def iniciar_programa():
    global partidas_ganadas, partidas_perdidas, partidas_empatadas
    try:
        eleccion = int(request.form.get("eleccion"))
    except (ValueError, TypeError):
        return render_template("Debes ingresar un número y tiene que haber al menos 1 elemento.")

    eleccion_random = obtener_resultado_random()

    resultado = {
        1: "Piedra",
        2: "Papel",
        3: "Tijera"
    }

    ganador = {
        1: 3,
        2: 1,
        3: 2
    }

    ganador_real = ganador[eleccion] == eleccion_random

    if eleccion == eleccion_random:
        ganador_real = None
        partidas_empatadas += 1
    elif ganador_real:
        partidas_ganadas += 1
    elif not ganador_real:
        partidas_perdidas += 1
    else:
        ganador_real = "Esa opción no existe."

    return render_template("index.html", resultado_maquina=resultado[eleccion_random], resultado_usuario=resultado[eleccion], ganador=ganador_real)

@app.route("/volver_a_menu", methods=["POST"])
def volver():
    return redirect(url_for("inicio"))

app.run(debug=True)