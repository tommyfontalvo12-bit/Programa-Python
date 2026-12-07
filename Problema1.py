# Nombre: Tommy Bradley Fontalvo Fajardo
# Grupo: 213022_511
# Problema 1 - Fase 5

def clasificar_sesion(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# Datos: ID, duracion en segundos, clics
fila1 = [1001, 200, 10]
fila2 = [1002, 45, 5]
fila3 = [1003, 120, 6]
fila4 = [1004, 90, 2]
fila5 = [1005, 160, 9]

matriz_sesiones = [fila1, fila2, fila3, fila4, fila5]

print("--- INFORME DE COMPROMISO ---")
for sesion in matriz_sesiones:
    cliente = sesion[0]
    tiempo = sesion[1]
    cantidad_clics = sesion[2]
    
    resultado = clasificar_sesion(tiempo, cantidad_clics)
    print("ID Cliente:", cliente, "- Compromiso:", resultado)
