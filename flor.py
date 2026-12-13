
import turtle
import math
import colorsys
import random
import time

# ==========================================
# CONFIGURACIÓN GENERAL
# ==========================================

ANCHO = 1100
ALTO = 850
SUELO = -330

CAPAS = 28
PASO_ANGULAR = 6
VELOCIDAD = 0.005

random.seed(42)

pantalla = turtle.Screen()
pantalla.setup(ANCHO, ALTO)
pantalla.bgcolor("black")
pantalla.title("Un jardín de flores")
pantalla.colormode(1.0)
pantalla.tracer(0, 0)


def crear_lapiz():
    lapiz = turtle.Turtle()
    lapiz.hideturtle()
    lapiz.speed(0)
    lapiz.penup()
    return lapiz


lapiz_pasto = crear_lapiz()

# ==========================================
# CONFIGURACIÓN DE LAS FLORES
# ==========================================

flores = [
    {
        "tipo": "margarita",
        "x": -330,
        "y": 110,
        "tamano": 145,
        "petalos": 9,
        "curva": 25,
        "lapiz": crear_lapiz()
    },
    {
        "tipo": "girasol",
        "x": 0,
        "y": 190,
        "tamano": 195,
        "petalos": 18,
        "curva": -30,
        "lapiz": crear_lapiz()
    },
    {
        "tipo": "tulipan",
        "x": 330,
        "y": 45,
        "tamano": 180,
        "petalos": 3,
        "curva": 20,
        "lapiz": crear_lapiz()
    }
]


# ==========================================
# FUNCIONES AUXILIARES
# ==========================================

def mover(lapiz, x, y):
    lapiz.penup()
    lapiz.goto(x, y)
    lapiz.pendown()


def actualizar():
    pantalla.update()
    time.sleep(VELOCIDAD)


def rotar(x, y, angulo):
    xr = x * math.cos(angulo) - y * math.sin(angulo)
    yr = x * math.sin(angulo) + y * math.cos(angulo)

    return xr, yr


# ==========================================
# DIBUJAR PASTO
# ==========================================

def dibujar_pasto(cantidad=600):

    for i in range(cantidad):

        x = random.uniform(-ANCHO / 2, ANCHO / 2)
        y = random.uniform(SUELO - 100, SUELO)

        altura = random.uniform(25, 100)
        inclinacion = random.uniform(-35, 35)

        lapiz_pasto.pencolor(
            random.uniform(0.04, 0.22),
            random.uniform(0.25, 0.70),
            random.uniform(0.03, 0.18)
        )

        lapiz_pasto.pensize(random.uniform(1, 3))

        mover(lapiz_pasto, x, y)

        for j in range(11):

            t = j / 10

            px = x + inclinacion * t**2
            py = y + altura * t

            lapiz_pasto.goto(px, py)

        if i % 30 == 0:
            actualizar()

    actualizar()


# ==========================================
# POSICIÓN MATEMÁTICA DE LOS TALLOS
# ==========================================

def posicion_tallo(flor, t):

    x = flor["x"] + flor["curva"] * math.sin(
        math.pi * t
    )

    y = SUELO + (flor["y"] - SUELO) * t

    return x, y


# ==========================================
# CRECIMIENTO SIMULTÁNEO DE LOS TALLOS
# ==========================================

def dibujar_tallos():

    pasos = 150

    for i in range(pasos + 1):

        t = i / pasos

        for flor in flores:

            lapiz = flor["lapiz"]
            x, y = posicion_tallo(flor, t)

            lapiz.penup()
            lapiz.goto(x, y)

            # Parte oscura
            lapiz.dot(
                12 - 5 * t,
                (0.07, 0.30, 0.10)
            )

            # Iluminación del tallo
            lapiz.goto(x - 2, y)

            lapiz.dot(
                5 - 2 * t,
                (0.30, 0.65, 0.20)
            )

        if i % 2 == 0:
            actualizar()

    actualizar()


# ==========================================
# FORMA MATEMÁTICA DE LAS HOJAS
# ==========================================

def punto_hoja(t, lado, longitud, ancho, angulo):

    x = longitud * t

    y = (
        lado
        * ancho
        * math.sin(math.pi * t)**0.9
    )

    return rotar(x, y, math.radians(angulo))


def dibujar_hoja(flor, altura, angulo, escala):

    lapiz = flor["lapiz"]

    x, y = posicion_tallo(flor, altura)

    longitud = flor["tamano"] * 0.85 * escala
    ancho = longitud * 0.25

    lapiz.pensize(1.5)
    lapiz.pencolor("#65a844")
    lapiz.fillcolor("#174926")

    mover(lapiz, x, y)

    lapiz.begin_fill()

    # Contorno superior
    for i in range(51):

        t = i / 50

        px, py = punto_hoja(
            t, 1, longitud, ancho, angulo
        )

        lapiz.goto(x + px, y + py)

    # Contorno inferior
    for i in range(50, -1, -1):

        t = i / 50

        px, py = punto_hoja(
            t, -1, longitud, ancho, angulo
        )

        lapiz.goto(x + px, y + py)

    lapiz.end_fill()

    # Nervadura central
    lapiz.pensize(1.5)
    lapiz.pencolor("#86bd55")

    mover(lapiz, x, y)

    px, py = punto_hoja(
        1, 0, longitud, ancho, angulo
    )

    lapiz.goto(x + px, y + py)

    # Nervaduras secundarias
    lapiz.pensize(1)
    lapiz.pencolor("#397c31")

    for i in range(1, 12):

        t = i / 14

        px, py = punto_hoja(
            t, 0, longitud, ancho, angulo
        )

        for lado in [-1, 1]:

            tx, ty = punto_hoja(
                min(t + 0.16, 1),
                lado,
                longitud,
                ancho,
                angulo
            )

            mover(lapiz, x + px, y + py)

            lapiz.goto(x + tx, y + ty)


def dibujar_hojas():

    for flor in flores:
        dibujar_hoja(flor, 0.30, 145, 1)

    actualizar()

    for flor in flores:
        dibujar_hoja(flor, 0.55, 35, 0.95)

    actualizar()

    for flor in flores:
        dibujar_hoja(flor, 0.72, 150, 0.55)

    actualizar()


# ==========================================
# FLOR 1: MARGARITA ROSA
# ==========================================

def dibujar_margarita(flor, progreso):

    lapiz = flor["lapiz"]

    longitud = flor["tamano"] * (
        0.25 + 0.75 * progreso
    )

    ancho = longitud * 0.40

    color = colorsys.hsv_to_rgb(
        0.91 + 0.04 * progreso,
        0.35 + 0.40 * progreso,
        1.0 - 0.35 * progreso
    )

    lapiz.pencolor(color)
    lapiz.pensize(1)

    for petalo in range(flor["petalos"]):

        angulo = (
            2 * math.pi * petalo
            / flor["petalos"]
        )

        mover(lapiz, flor["x"], flor["y"])

        for grado in range(0, 361, PASO_ANGULAR):

            t = math.radians(grado)

            # Pétalos anchos y redondeados
            x = longitud * (1 - math.cos(t)) / 2
            y = ancho * math.sin(t)

            xr, yr = rotar(x, y, angulo)

            lapiz.goto(
                flor["x"] + xr,
                flor["y"] + yr
            )


# ==========================================
# FLOR 2: GIRASOL DORADO
# ==========================================

def dibujar_girasol(flor, progreso):

    lapiz = flor["lapiz"]

    longitud = flor["tamano"] * (
        0.25 + 0.75 * progreso
    )

    ancho = longitud * 0.26

    color = colorsys.hsv_to_rgb(
        0.13 - 0.04 * progreso,
        0.85,
        1.0 - 0.40 * progreso
    )

    lapiz.pencolor(color)
    lapiz.pensize(1)

    for petalo in range(flor["petalos"]):

        angulo = (
            2 * math.pi * petalo
            / flor["petalos"]
        )

        mover(lapiz, flor["x"], flor["y"])

        for grado in range(0, 361, PASO_ANGULAR):

            t = math.radians(grado)

            # Pétalos alargados y puntiagudos
            x = longitud * (1 - math.cos(t)) / 2

            y = (
                ancho
                * math.sin(t)
                * abs(math.sin(t / 2))
            )

            xr, yr = rotar(x, y, angulo)

            lapiz.goto(
                flor["x"] + xr,
                flor["y"] + yr
            )


# ==========================================
# FLOR 3: TULIPÁN MORADO
# ==========================================

def bezier(t, p0, p1, p2, p3):

    x = (
        (1 - t)**3 * p0[0]
        + 3 * (1 - t)**2 * t * p1[0]
        + 3 * (1 - t) * t**2 * p2[0]
        + t**3 * p3[0]
    )

    y = (
        (1 - t)**3 * p0[1]
        + 3 * (1 - t)**2 * t * p1[1]
        + 3 * (1 - t) * t**2 * p2[1]
        + t**3 * p3[1]
    )

    return x, y


def dibujar_curva(lapiz, cx, cy, puntos, escala):

    for i in range(41):

        t = i / 40

        x, y = bezier(t, *puntos)

        lapiz.goto(
            cx + x * escala,
            cy + y * escala
        )


def dibujar_tulipan(flor, progreso):

    lapiz = flor["lapiz"]

    escala = (flor["tamano"] / 180) * (
        0.20 + 0.80 * progreso
    )

    cx = flor["x"]
    cy = flor["y"]

    color = colorsys.hsv_to_rgb(
        0.80,
        0.40 + 0.40 * progreso,
        1.0 - 0.30 * progreso
    )

    lapiz.pencolor(color)
    lapiz.pensize(1)

    # Pétalos laterales
    for lado in [-1, 1]:

        mover(lapiz, cx, cy)

        puntos = [
            (0, 0),
            (lado * 110, 20),
            (lado * 85, 120),
            (lado * 65, 160)
        ]

        dibujar_curva(
            lapiz, cx, cy, puntos, escala
        )

        puntos = [
            (lado * 65, 160),
            (lado * 10, 130),
            (lado * 15, 40),
            (0, 0)
        ]

        dibujar_curva(
            lapiz, cx, cy, puntos, escala
        )

    # Pétalo central
    lapiz.pencolor(
        colorsys.hsv_to_rgb(
            0.83, 0.55, 0.95
        )
    )

    mover(lapiz, cx, cy)

    puntos = [
        (0, 0),
        (-65, 70),
        (-40, 155),
        (0, 180)
    ]

    dibujar_curva(
        lapiz, cx, cy, puntos, escala
    )

    puntos = [
        (0, 180),
        (40, 155),
        (65, 70),
        (0, 0)
    ]

    dibujar_curva(
        lapiz, cx, cy, puntos, escala
    )


# ==========================================
# FLORECIMIENTO SIMULTÁNEO
# ==========================================

def florecer():

    for capa in range(CAPAS):

        progreso = capa / (CAPAS - 1)

        for flor in flores:

            tipo = flor["tipo"]

            if tipo == "margarita":
                dibujar_margarita(flor, progreso)

            elif tipo == "girasol":
                dibujar_girasol(flor, progreso)

            elif tipo == "tulipan":
                dibujar_tulipan(flor, progreso)

        actualizar()


# ==========================================
# CENTROS Y SEMILLAS
# ==========================================

def dibujar_centros():

    angulo_dorado = math.radians(137.508)

    flores_centro = [
        flor for flor in flores
        if flor["tipo"] != "tulipan"
    ]

    for flor in flores_centro:

        lapiz = flor["lapiz"]

        radio = (
            45 if flor["tipo"] == "girasol"
            else 26
        )

        flor["radio"] = radio

        lapiz.penup()
        lapiz.goto(flor["x"], flor["y"])

        if flor["tipo"] == "girasol":
            lapiz.dot(radio * 2, "#49260e")
        else:
            lapiz.dot(radio * 2, "#bb7922")

    actualizar()

    cantidad = 600

    for i in range(cantidad):

        for flor in flores_centro:

            lapiz = flor["lapiz"]

            radio = (
                flor["radio"]
                * 0.92
                * math.sqrt(i / cantidad)
            )

            angulo = i * angulo_dorado

            x = flor["x"] + radio * math.cos(angulo)
            y = flor["y"] + radio * math.sin(angulo)

            lapiz.penup()
            lapiz.goto(x, y)

            if flor["tipo"] == "girasol":

                color = colorsys.hsv_to_rgb(
                    random.uniform(0.05, 0.11),
                    0.80,
                    random.uniform(0.25, 0.85)
                )

                tamano = random.uniform(2, 4)

            else:

                color = colorsys.hsv_to_rgb(
                    random.uniform(0.10, 0.16),
                    0.85,
                    random.uniform(0.55, 1)
                )

                tamano = random.uniform(1, 2.5)

            lapiz.dot(tamano, color)

        if i % 15 == 0:
            actualizar()

    actualizar()


# ==========================================
# PROGRAMA PRINCIPAL
# ==========================================

def main():

    dibujar_pasto()

    dibujar_tallos()

    dibujar_hojas()

    florecer()

    dibujar_centros()

    # Pasto adicional en primer plano
    dibujar_pasto(150)

    pantalla.update()
    pantalla.exitonclick()


if __name__ == "__main__":
    main()
