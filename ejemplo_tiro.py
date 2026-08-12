from fisica import tiro_oblicuo, graficar_tiro_oblicuo, animar_tiro_oblicuo

resultado = tiro_oblicuo(
    velocidad_inicial=20.0,
    angulo=45.0,
    altura_inicial=0.0,
    divisiones=50
)

graficar_tiro_oblicuo(resultado)

animar_tiro_oblicuo(resultado)