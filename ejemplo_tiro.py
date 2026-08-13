from fisica import tiro_oblicuo, graficar_tiro_oblicuo, animar_tiro_oblicuo

datos = tiro_oblicuo(velocidad_inicial=25.0, angulo=45.0, altura_inicial=2.0, divisiones=100)

if datos:
    print("Simulación de Tiro Oblicuo exitosa:")
    print(f"Tiempo total de vuelo: {datos['t'][-1]:.2f} s")
    print(f"Alcance máximo horizontal: {datos['x'][-1]:.2f} m")
    print(f"Altura máxima alcanzada: {max(datos['y']):.2f} m")
    
    graficar_tiro_oblicuo(datos)
    animar_tiro_oblicuo(datos)