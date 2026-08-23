"""Cálculos cinemáticos para diferentes tipos de movimiento.

Este módulo contiene las funciones para calcular las trayectorias de:
- Movimiento Rectilíneo Uniforme (MRU)
- Movimiento Rectilíneo Uniformemente Variado (MRUV)
- Tiro Oblicuo (Movimiento parabólico)

Todos los cálculos y estructuras de datos se resuelven utilizando listas de Python,
la cantidad de divisiones y el módulo estándar 'math' para evitar dependencias de numpy.
"""

#importar librerias necesarias y modulo de constantes !
import math

def calcular_lista_tiempo(tiempo_final: float, divisiones: int) -> list[float]:
    """Genera una lista de tiempos desde 0 hasta tiempo_final dividida en N intervalos.

    Args:
        tiempo_final (float): Tiempo de finalización.
        divisiones (int): Cantidad de divisiones de tiempo.

    Returns:
        list[float]: Lista con los instantes de tiempo.
    """
    lista_de_tiempos_calculados =[]
    valor_de_intervalos = tiempo_final / divisiones
    valor_de_tiempo = 0
    while True:
        if valor_de_tiempo != tiempo_final:
                lista_de_tiempos_calculados.append(valor_de_tiempo)
                valor_de_tiempo = valor_de_tiempo + valor_de_intervalos
        else:
            lista_de_tiempos_calculados.append(tiempo_final)
            break
    return lista_de_tiempos_calculados
    


# --- FUNCIONES DE MRU ---

def calcular_posicion_mru(posicion_inicial: float, velocidad: float, t: float) -> float:
    """Calcula la posición para un MRU en un tiempo t."""
    "Xf = Xo + v . t"
    posicion = posicion_inicial + (velocidad * t)
    return posicion
    

def mru(
    posicion_inicial: float,
    velocidad: float,
    tiempo_final: float,
    divisiones: int,
) -> dict[str, list[float]]:
    """Calcula la posición, velocidad y aceleración para un MRU.

    Args:
        posicion_inicial (float): Posición inicial del móvil (en metros).
        velocidad (float): Velocidad constante del móvil (en m/s).
        tiempo_final (float): Tiempo de finalización del movimiento (en segundos).
        divisiones (int): Cantidad de divisiones de tiempo para la simulación.

    Returns:
        dict[str, list[float]]: Un diccionario con las siguientes claves:
            - 't': Lista de tiempos.
            - 'x': Lista de posiciones en función del tiempo.
            - 'v': Lista de velocidades en función del tiempo.
            - 'a': Lista de aceleraciones en función del tiempo.

    Valida que el tiempo final sea positivo y que la cantidad de divisiones sea mayor a cero
    """
    diccionario_de_datos = {}
    
    lista_de_tiempos = []
    lista_de_posiciones = []
    lista_de_velocidades = []
    lista_de_aceleraciones = []

    lista_de_tiempos = calcular_lista_tiempo(tiempo_final, divisiones)
    diccionario_de_datos["t"] = lista_de_tiempos
    
    for tiempo in lista_de_tiempos:
        lista_de_posiciones.append(calcular_posicion_mru(posicion_inicial, velocidad, tiempo))
        lista_de_velocidades.append(velocidad)
        lista_de_aceleraciones.append(0)
    
    diccionario_de_datos["x"] = lista_de_posiciones
    diccionario_de_datos["v"] = lista_de_velocidades
    diccionario_de_datos["a"] = lista_de_aceleraciones

    return diccionario_de_datos
    
# --- FUNCIONES DE MRUV ---

def calcular_posicion_mruv(
    posicion_inicial: float,
    velocidad_inicial: float,
    aceleracion: float,
    t: float,
) -> float:
    """Calcula la posición para un MRUV en un tiempo t."""
    "X(t) = Xo + Vo . t + 1/2 . a . t^2"
    posicion = posicion_inicial + velocidad_inicial * t + 0.5 * aceleracion * t**2
    return posicion
    


def calcular_velocidad_mruv(velocidad_inicial: float, aceleracion: float, t: float) -> float:
    """Calcula la velocidad para un MRUV en un tiempo t."""
    "Vf = Vo + a . t"
    velocidad = velocidad_inicial + aceleracion * t
    return velocidad


def mruv(
    posicion_inicial: float,
    velocidad_inicial: float,
    aceleracion: float,
    tiempo_final: float,
    divisiones: int,
) -> dict[str, list[float]]:
    """Calcula la posición, velocidad y aceleración para un MRUV.

    Args:
        posicion_inicial (float): Posición inicial del móvil (en metros).
        velocidad_inicial (float): Velocidad inicial del móvil (en m/s).
        aceleracion (float): Aceleración constante del móvil (en m/s^2).
        tiempo_final (float): Tiempo de finalización del movimiento (en segundos).
        divisiones (int): Cantidad de divisiones de tiempo para la simulación.

    Returns:
        dict[str, list[float]]: Un diccionario con las siguientes claves:
            - 't': Lista de tiempos.
            - 'x': Lista de posiciones en función del tiempo.
            - 'v': Lista de velocidades en función del tiempo.
            - 'a': Lista de aceleraciones en función del tiempo.

    Valida que el tiempo final sea positivo y que la cantidad de divisiones sea mayor a cero
    """
    diccionario_de_datos = {}
    
    lista_de_tiempos = []
    lista_de_posiciones = []
    lista_de_velocidades = []
    lista_de_aceleraciones = []

    lista_de_tiempos = calcular_lista_tiempo(tiempo_final, divisiones)
    diccionario_de_datos["t"] = lista_de_tiempos
    
    velocidad_final = calcular_velocidad_mruv(velocidad_inicial, aceleracion, tiempo_final)
    valor_de_aceleracion = (velocidad_final - velocidad_inicial) / tiempo_final
    
    for tiempo in lista_de_tiempos:
        lista_de_posiciones.append(calcular_posicion_mruv(posicion_inicial, velocidad_inicial, aceleracion, tiempo))
        lista_de_velocidades.append(calcular_velocidad_mruv(velocidad_inicial, aceleracion, tiempo))
        lista_de_aceleraciones.append(valor_de_aceleracion)
    
    diccionario_de_datos["x"] = lista_de_posiciones
    diccionario_de_datos["v"] = lista_de_velocidades
    diccionario_de_datos["a"] = lista_de_aceleraciones

    return diccionario_de_datos

# --- FUNCIONES DE TIRO OBLICUO ---

def obtener_componentes_velocidad(velocidad_inicial: float, angulo: float) -> tuple:
    """Calcula las componentes horizontal (x) y vertical (y) de la velocidad inicial.

    Args:
        velocidad_inicial (float): Magnitud de la velocidad inicial.
        angulo (float): Ángulo respecto a la horizontal en grados.

    Returns:
        tuple: (v0x, v0y) componentes de la velocidad inicial.
    """
    angulo_en_radianes = math.radians(angulo)
    velocidad_inicial_x = velocidad_inicial * math.cos(angulo_en_radianes)
    velocidad_inicial_y = velocidad_inicial * math.sin(angulo_en_radianes)

    return velocidad_inicial_x, velocidad_inicial_y


def calcular_tiempo_vuelo(velocidad_inicial_y: float, altura_inicial: float) -> float:
    """Calcula el tiempo de vuelo de un tiro oblicuo hasta que vuelve a y = 0.

    Args:
        velocidad_inicial_y (float): Velocidad inicial vertical (v0y).
        altura_inicial (float): Altura inicial.

    Returns:
        float: Tiempo total de vuelo en segundos.

    Valida que el discriminante de la funcion cuadrática asociada sea positivo
    (2 Raices Reales Distintas)
    """
    gravedad = 9.81

    a = -0.5 * gravedad
    b = velocidad_inicial_y
    c = altura_inicial

    discriminante = b**2 - 4 * a * c

    if discriminante < 0:
        raise ValueError("El discriminante debe ser positivo.")

    tiempo_1 = (-b + math.sqrt(discriminante)) / (2 * a)
    tiempo_2 = (-b - math.sqrt(discriminante)) / (2 * a)

    if tiempo_1 >= 0 and tiempo_2 >= 0:
        return max(tiempo_1, tiempo_2)
    elif tiempo_1 >= 0:
        return tiempo_1
    else:
        return tiempo_2


def tiro_oblicuo(
    velocidad_inicial: float,
    angulo: float,
    altura_inicial: float,
    divisiones: int,
) -> dict[str, list[float]]:
    """Calcula las variables de la trayectoria de un tiro oblicuo.

    El tiempo de vuelo se calcula automáticamente hasta que la altura vuelve a ser cero.
    El movimiento se modela como la composición de un MRU (eje X) y un MRUV (eje Y).
    """
    gravedad = 9.81

    velocidad_inicial_x, velocidad_inicial_y = obtener_componentes_velocidad(
        velocidad_inicial, angulo
    )

    tiempo_final = calcular_tiempo_vuelo(
        velocidad_inicial_y, altura_inicial
    )

    lista_de_tiempos = calcular_lista_tiempo(tiempo_final, divisiones)

    lista_de_posiciones_x = []
    lista_de_posiciones_y = []
    lista_de_velocidades_x = []
    lista_de_velocidades_y = []
    lista_de_aceleraciones_x = []
    lista_de_aceleraciones_y = []

    for tiempo in lista_de_tiempos:
        lista_de_posiciones_x.append(
            calcular_posicion_mru(0, velocidad_inicial_x, tiempo)
        )

        lista_de_posiciones_y.append(
            calcular_posicion_mruv(
                altura_inicial,
                velocidad_inicial_y,
                -gravedad,
                tiempo
            )
        )

        lista_de_velocidades_x.append(velocidad_inicial_x)

        lista_de_velocidades_y.append(
            calcular_velocidad_mruv(
                velocidad_inicial_y,
                -gravedad,
                tiempo
            )
        )

        lista_de_aceleraciones_x.append(0)
        lista_de_aceleraciones_y.append(-gravedad)

    return {
        "t": lista_de_tiempos,
        "x": lista_de_posiciones_x,
        "y": lista_de_posiciones_y,
        "vx": lista_de_velocidades_x,
        "vy": lista_de_velocidades_y,
        "ax": lista_de_aceleraciones_x,
        "ay": lista_de_aceleraciones_y
    }

# def obtener_componentes_velocidad(velocidad_inicial: float, angulo: float) -> tuple:
#     """Calcula las componentes horizontal (x) y vertical (y) de la velocidad inicial.
# 
#     Args:
#         velocidad_inicial (float): Magnitud de la velocidad inicial.
#         angulo (float): Ángulo respecto a la horizontal en grados.
# 
#     Returns:
#         tuple: (v0x, v0y) componentes de la velocidad inicial.
#     """
#     
# 
# 
# def calcular_tiempo_vuelo(velocidad_inicial_y: float, altura_inicial: float) -> float:
#     """Calcula el tiempo de vuelo de un tiro oblicuo hasta que vuelve a y = 0.
# 
#     Args:
#         velocidad_inicial_y (float): Velocidad inicial vertical (v0y).
#         altura_inicial (float): Altura inicial.
# 
#     Returns:
#         float: Tiempo total de vuelo en segundos.
# 
#     Valida que el discriminante de la funcion cuadrática asociada sea positivo
#     (2 Raices Reales Distintas)
#     """
# 
# 
# def tiro_oblicuo(
#     velocidad_inicial: float,
#     angulo: float,
#     altura_inicial: float,
#     divisiones: int,
# ) -> dict[str, list[float]]:
#     """Calcula las variables de la trayectoria de un tiro oblicuo.
# 
#     El tiempo de vuelo se calcula automáticamente hasta que la altura vuelve a ser cero.
#     El movimiento se modela como la composición de un MRU (eje X) y un MRUV (eje Y).
# 
#     Args:
#         velocidad_inicial (float): Magnitud de la velocidad inicial (en m/s).
#         angulo (float): Ángulo de disparo respecto a la horizontal (en grados).
#         altura_inicial (float): Altura inicial desde la que se lanza el proyectil (en metros).
#         divisiones (int): Cantidad de divisiones de tiempo para la simulación.
# 
#     Returns:
#         dict[str, list[float]]: Un diccionario con las siguientes claves:
#             - 't': Lista de tiempos de vuelo.
#             - 'x': Lista de posiciones horizontales.
#             - 'y': Lista de posiciones verticales (alturas).
#             - 'vx': Lista de velocidad en el eje X (constante).
#             - 'vy': Lista de velocidad en el eje Y.
#             - 'ax': Lista de aceleración en el eje X (cero).
#             - 'ay': Lista de aceleración en el eje Y (-G).
#     """
# 