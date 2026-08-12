from fisica import mru, graficar_mru_mruv

datos = mru(
    posicion_inicial=0,
    velocidad=7,
    tiempo_final=6,
    divisiones=35,
)

graficar_mru_mruv(datos)