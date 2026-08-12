from fisica import mruv, graficar_mru_mruv

resultado = mruv(
    posicion_inicial=0.0,
    velocidad_inicial=5.0,
    aceleracion=2.0,
    tiempo_final=10.0,
    divisiones=20
)

graficar_mru_mruv(resultado)