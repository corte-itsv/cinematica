import math
from fisica.constantes import G

def calcular_lista_tiempo(tiempo_final: float, divisiones: int) -> list[float]:
    if divisiones <= 0:
        return []
    paso = tiempo_final / divisiones
    return [i * paso for i in range(divisiones + 1)]

def calcular_posicion_mru(posicion_inicial: float, velocidad: float, t: float) -> float:
    return posicion_inicial + velocidad * t

def mru(
    posicion_inicial: float,
    velocidad: float,
    tiempo_final: float,
    divisiones: int,
) -> dict[str, list[float]]:
    if tiempo_final < 0 or divisiones <= 0:
        return None
    
    t = calcular_lista_tiempo(tiempo_final, divisiones)
    x = [calcular_posicion_mru(posicion_inicial, velocidad, ti) for ti in t]
    v = [velocidad for _ in t]
    a = [0.0 for _ in t]
    
    return {"t": t, "x": x, "v": v, "a": a}

def calcular_posicion_mruv(
    posicion_inicial: float,
    velocidad_inicial: float,
    aceleracion: float,
    t: float,
) -> float:
    return posicion_inicial + velocidad_inicial * t + 0.5 * aceleracion * (t ** 2)

def calcular_velocidad_mruv(velocidad_inicial: float, aceleracion: float, t: float) -> float:
    return velocidad_inicial + aceleracion * t

def mruv(
    posicion_inicial: float,
    velocidad_inicial: float,
    aceleracion: float,
    tiempo_final: float,
    divisiones: int,
) -> dict[str, list[float]]:
    if tiempo_final < 0 or divisiones <= 0:
        return None
    
    t = calcular_lista_tiempo(tiempo_final, divisiones)
    x = [calcular_posicion_mruv(posicion_inicial, velocidad_inicial, aceleracion, ti) for ti in t]
    v = [calcular_velocidad_mruv(velocidad_inicial, aceleracion, ti) for ti in t]
    a = [aceleracion for _ in t]
    
    return {"t": t, "x": x, "v": v, "a": a}

def obtener_componentes_velocidad(velocidad_inicial: float, angulo: float) -> tuple[float, float]:
    rad = math.radians(angulo)
    v0x = velocidad_inicial * math.cos(rad)
    v0y = velocidad_inicial * math.sin(rad)
    return v0x, v0y

def calcular_tiempo_vuelo(velocidad_inicial_y: float, altura_inicial: float) -> float:
    discriminante = velocidad_inicial_y ** 2 + 2 * G * altura_inicial
    if discriminante < 0:
        return None
    
    t_vuelo = (velocidad_inicial_y + math.sqrt(discriminante)) / G
    if t_vuelo <= 0:
        return None
    
    return t_vuelo

def tiro_oblicuo(
    velocidad_inicial: float,
    angulo: float,
    altura_inicial: float,
    divisiones: int,
) -> dict[str, list[float]]:
    if divisiones <= 0:
        return None
    
    v0x, v0y = obtener_componentes_velocidad(velocidad_inicial, angulo)
    t_vuelo = calcular_tiempo_vuelo(v0y, altura_inicial)
    
    if t_vuelo is None or t_vuelo <= 0:
        return None
    
    t = calcular_lista_tiempo(t_vuelo, divisiones)
    x = [v0x * ti for ti in t]
    y = [altura_inicial + v0y * ti - 0.5 * G * (ti ** 2) for ti in t]
    vx = [v0x for _ in t]
    vy = [v0y - G * ti for ti in t]
    ax = [0.0 for _ in t]
    ay = [-G for _ in t]
    
    return {"t": t, "x": x, "y": y, "vx": vx, "vy": vy, "ax": ax, "ay": ay}