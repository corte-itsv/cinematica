from fisica import tiro_oblicuo, graficar_tiro_oblicuo

datos = tiro_oblicuo(
    velocidad_inicial=55,
    angulo=67,
    altura_inicial=0,
    divisiones=120,
)

graficar_tiro_oblicuo(datos)