import random

class numeroAleatorio:
    def obtener_resultado_random():
        numero_random = random.choice([1, 2, 3])
        return numero_random

class Usuario:
    def __init__(self):
        self.ganadas = 0
        self.perdidas = 0
        self.empates = 0

    def obtener_estadisticas(self):
        return self.ganadas, self.perdidas, self.empates

    def iniciar_programa_logica(self, eleccion):
        eleccion_random = numeroAleatorio.obtener_resultado_random()
        
        VALORES = {
            1: "Piedra",
            2: "Papel",
            3: "Tijera"
        }
    
        GANADOR = {
            1: 3,
            2: 1,
            3: 2
        }
    
        ganador_real = GANADOR[eleccion] == eleccion_random
        resultado_maquina = VALORES[eleccion_random]
        resultado_usuario = VALORES[eleccion]
    
        if eleccion == eleccion_random:
            ganador = "None"
            self.empates += 1
        elif ganador_real:
            ganador = "True"
            self.ganadas += 1
        else:
            ganador = "False"
            self.perdidas += 1

        return resultado_maquina, resultado_usuario, ganador