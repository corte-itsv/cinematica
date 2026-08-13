from fisica import mruv, graficar_mru_mruv

datos = mruv(posicion_inicial=0.0, velocidad_inicial=4.0, aceleracion=2.5, tiempo_final=8.0, divisiones=100)

if datos:
    print("Simulación MRUV exitosa:")
    print(f"Posición final: {datos['x'][-1]:.2f} m")
    print(f"Velocidad final: {datos['v'][-1]:.2f} m/s")
    print(f"Aceleración: {datos['a'][-1]:.2f} m/s²")
    graficar_mru_mruv(datos)