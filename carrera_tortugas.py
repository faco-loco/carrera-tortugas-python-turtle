import turtle
import time
import random
# CONFIGURACIÓN DE LA PANTALLA
pantalla = turtle.Screen()
pantalla.title("Carrera de Tortugas")
pantalla.bgcolor("lightyellow")
pantalla.setup(width=900, height=500)
# CREAR LAS TORTUGAS
colores = ["red", "blue", "green", "purple"]
tortugas = []
for i in range(4):
    corredor = turtle.Turtle()
    corredor.shape("turtle")
    corredor.color(colores[i])
    corredor.penup()
    corredor.goto(-350, 150 - i * 100)
    tortugas.append(corredor)
# TORTUGA PARA ESCRIBIR MENSAJES EN LA PANTALLA
mensaje = turtle.Turtle()
mensaje.hideturtle()
mensaje.penup()
mensaje.goto(0, -30)
# RETO 6: ESCENARIO (carriles, salida, meta y título)
def dibujar_cuadro(t, x, y, lado, color):
    """Dibuja un cuadrado relleno con la esquina inferior izquierda en (x, y)."""
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.color("black", color)
    t.pendown()
    t.begin_fill()
    for _ in range(4):
        t.forward(lado)
        t.left(90)
    t.end_fill()
    t.penup()


def dibujar_escenario():
    dibujante = turtle.Turtle()
    dibujante.hideturtle()
    dibujante.speed(0)
    pantalla.tracer(0)     

    # 1) CARRILES: 5 líneas horizontales (una entre cada tortuga)
    dibujante.color("gray")
    for y in range(-200, 201, 100):
        dibujante.penup()
        dibujante.goto(-400, y)
        dibujante.pendown()
        dibujante.goto(340, y)

    # 2) LÍNEA DE SALIDA
    dibujante.color("black")
    dibujante.pensize(4)
    dibujante.penup()
    dibujante.goto(-320, -200)
    dibujante.pendown()
    dibujante.goto(-320, 200)
    dibujante.pensize(1)
    dibujante.penup()
    dibujante.goto(-320, 205)
    dibujante.write("SALIDA", align="center", font=("Arial", 11, "bold"))

    # 3) META: bandera de ajedrez (2 columnas x 22 filas de cuadros de 20)
    for fila in range(22):
        for columna in range(2):
            if (fila + columna) % 2 == 0:
                color = "black"
            else:
                color = "white"
            dibujar_cuadro(dibujante, 300 + columna * 20, -220 + fila * 20, 20, color)
    dibujante.color("black")
    dibujante.goto(320, 224)
    dibujante.write("META", align="center", font=("Arial", 11, "bold"))

    # 4) TÍTULO dentro de la pantalla
    dibujante.color("darkblue")
    dibujante.goto(0, 210)
    dibujante.write("CARRERA DE TORTUGAS", align="center", font=("Arial", 20, "bold"))

    pantalla.tracer(1)


dibujar_escenario()
# FUNCIÓN PARA INICIAR LA CARRERA
def iniciar_carrera():
    ganador = None
    while ganador is None:
        for corredor in tortugas:
            pasos = random.randint(1, 15)

            # RETO 3: 20 % de probabilidad de impulso
            if random.randint(1, 100) <= 20:
                pasos = pasos + 20

            corredor.forward(pasos)
            if corredor.xcor() >= 300:
                ganador = corredor.pencolor()
                break
    return ganador
# RETO 1: PEDIR EL PRONÓSTICO Y VALIDARLO
def pedir_pronostico():
    pronostico = ""
    while pronostico not in colores:
        respuesta = pantalla.textinput(
            "Pronóstico", "¿Qué tortuga ganará?\n(red, blue, green, purple)"
        )
        if respuesta is None:
            respuesta = ""
        pronostico = respuesta.strip().lower()
        if pronostico not in colores:
            print("El color no es válido, por favor elige uno de:", colores)
    return pronostico
# RETO 2: CUENTA REGRESIVA
def cuenta_regresiva():
    for numero in [3, 2, 1]:
        mensaje.clear()
        mensaje.write(numero, align="center", font=("Arial", 60, "bold"))
        print(numero)
        time.sleep(1)
    mensaje.clear()
    mensaje.write("¡COMIENZA LA CARRERA!", align="center", font=("Arial", 30, "bold"))
    print("¡COMIENZA LA CARRERA!")
    time.sleep(1)
    mensaje.clear()
# RETO 4: MOSTRAR UN MENSAJE EN UN CUADRO BLANCO
def mostrar_mensaje(texto, color):
    mensaje.clear()

    # cuadro blanco con borde negro
    mensaje.color("black", "white")
    mensaje.goto(-230, -38)
    mensaje.pendown()
    mensaje.begin_fill()
    mensaje.goto(230, -38)
    mensaje.goto(230, 38)
    mensaje.goto(-230, 38)
    mensaje.goto(-230, -38)
    mensaje.end_fill()
    mensaje.penup()

    # texto dentro del cuadro, con el color del ganador
    mensaje.color(color)
    mensaje.goto(0, -32)
    mensaje.write(texto, align="center", font=("Arial", 20, "bold"))
# RETO 5: REINICIAR
def reiniciar_posiciones():
    pantalla.tracer(0)
    for i in range(len(tortugas)):
        tortugas[i].goto(-350, 150 - i * 100)
        tortugas[i].setheading(0)
    pantalla.tracer(1)
    mensaje.clear()
    mensaje.color("black")
    mensaje.goto(0, -30)


def quiere_jugar_otra_vez():
    respuesta = ""
    while respuesta not in ["s", "n"]:
        texto = pantalla.textinput("Reiniciar", "¿Jugar otra vez? (s / n)")
        if texto is None:
            texto = "n"
        respuesta = texto.strip().lower()
    return respuesta == "s"
# EJECUTAR EL JUEGO (se repite mientras el jugador quiera)
jugar_otra_vez = True
while jugar_otra_vez:
    reiniciar_posiciones()

    pronostico = pedir_pronostico()
    cuenta_regresiva()
    ganador = iniciar_carrera()

    print("¡Ganó la tortuga de color:", ganador, "!")
    if ganador == pronostico:
        resultado = "¡Acertaste!"
    else:
        resultado = "Perdiste. Elegiste " + pronostico
    print(resultado)

    mostrar_mensaje("¡Ganó la tortuga " + ganador + "!\n" + resultado, ganador)

    jugar_otra_vez = quiere_jugar_otra_vez()

turtle.done()