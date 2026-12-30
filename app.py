from flask import Flask, render_template, request, url_for, redirect
from logica import numeroAleatorio, Usuario

app = Flask(__name__)

num_random = numeroAleatorio()
usuario = Usuario()

@app.route('/')
def inicio():
    ganadas,perdidas,empates = usuario.obtener_estadisticas()
    return render_template("inicio.html", ganadas=ganadas, perdidas=perdidas, empates=empates)

@app.route("/jugar_de_nuevo", methods=["POST"])
def jugar():
    return redirect(url_for("index"))

@app.route("/volver_a_menu", methods=["POST"])
def volver():
    return redirect(url_for("inicio"))

@app.route("/index_html")
def index():
    return render_template("index.html")

@app.route("/iniciar_flujo", methods=["POST"])
def iniciar_programa():
    try:
        eleccion = int(request.form.get("eleccion"))
    except (ValueError, TypeError):
        return render_template("Debes ingresar un número y tiene que haber al menos 1 elemento.")

    resultado_maquina,resultado_usuario,ganador = usuario.iniciar_programa_logica(eleccion)

    return render_template("index.html", resultado_maquina=resultado_maquina, resultado_usuario=resultado_usuario, ganador=ganador)

app.run(debug=True)