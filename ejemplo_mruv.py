from fisica import mruv, graficar_mru_mruv

datos = mruv(
    posicion_inicial=0,
    velocidad_inicial=50,
    aceleracion=-9.81,
    tiempo_final=12,
    divisiones=35,
)

graficar_mru_mruv(datos)