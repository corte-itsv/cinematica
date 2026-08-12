from fisica import mru, graficar_mru_mruv

resultado = mru(
    posicion_inicial=0.0,
    velocidad=5.0,
    tiempo_final=10.0,
    divisiones=20
)

graficar_mru_mruv(resultado)