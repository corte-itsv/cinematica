from fisica import mru, graficar_mru_mruv

datos = mru(posicion_inicial=5.0, velocidad=12.0, tiempo_final=10.0, divisiones=100)

if datos:
    print("Simulación MRU exitosa:")
    print(f"Posición final: {datos['x'][-1]:.2f} m")
    print(f"Velocidad constante: {datos['v'][-1]:.2f} m/s")
    graficar_mru_mruv(datos)