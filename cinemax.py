# ===== CineMax - Sistema de Reservas =====
# Proyecto Final - Fundamentos de Python 1

DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
FORMATOS = ["Normal", "3D", "4DX", "CXC"]
FILAS = ["A", "B", "C", "D", "E"]
COLUMNAS = 6

# Cartelera: cada día tiene 5 funciones (una por sala).
# El horario y el formato rotan día a día.
cartelera = {
    "Lunes": [
        {"pelicula": "Resident Evil: Bienvenidos a Raccoon City", "sala": 1, "horario": "3:00 PM", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame", "sala": 2, "horario": "4:30 PM", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre", "sala": 3, "horario": "6:00 PM", "formato": "4DX"},
        {"pelicula": "Rápido y Furioso", "sala": 4, "horario": "7:15 PM", "formato": "CXC"},
        {"pelicula": "El Final", "sala": 5, "horario": "9:00 PM", "formato": "Normal"},
    ],
    "Martes": [
        {"pelicula": "Resident Evil: Bienvenidos a Raccoon City", "sala": 3, "horario": "4:00 PM", "formato": "3D"},
        {"pelicula": "Avengers: Endgame", "sala": 5, "horario": "5:30 PM", "formato": "4DX"},
        {"pelicula": "Los Juegos del Hambre", "sala": 1, "horario": "6:45 PM", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso", "sala": 2, "horario": "8:00 PM", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 4, "horario": "9:30 PM", "formato": "3D"},
    ],
    "Miércoles": [
        {"pelicula": "Resident Evil: Bienvenidos a Raccoon City", "sala": 5, "horario": "2:30 PM", "formato": "CXC"},
        {"pelicula": "Avengers: Endgame", "sala": 1, "horario": "4:15 PM", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre", "sala": 2, "horario": "6:00 PM", "formato": "3D"},
        {"pelicula": "Rápido y Furioso", "sala": 3, "horario": "7:30 PM", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 4, "horario": "9:15 PM", "formato": "Normal"},
    ],
    "Jueves": [
        {"pelicula": "Resident Evil: Bienvenidos a Raccoon City", "sala": 2, "horario": "3:45 PM", "formato": "4DX"},
        {"pelicula": "Avengers: Endgame", "sala": 4, "horario": "5:00 PM", "formato": "CXC"},
        {"pelicula": "Los Juegos del Hambre", "sala": 5, "horario": "6:30 PM", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso", "sala": 1, "horario": "8:15 PM", "formato": "3D"},
        {"pelicula": "El Final", "sala": 3, "horario": "9:45 PM", "formato": "4DX"},
    ],
    "Viernes": [
        {"pelicula": "Resident Evil: Bienvenidos a Raccoon City", "sala": 4, "horario": "4:00 PM", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame", "sala": 3, "horario": "5:45 PM", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre", "sala": 1, "horario": "7:00 PM", "formato": "4DX"},
        {"pelicula": "Rápido y Furioso", "sala": 5, "horario": "8:30 PM", "formato": "CXC"},
        {"pelicula": "El Final", "sala": 2, "horario": "10:00 PM", "formato": "Normal"},
    ],
    "Sábado": [
        {"pelicula": "Resident Evil: Bienvenidos a Raccoon City", "sala": 1, "horario": "2:00 PM", "formato": "3D"},
        {"pelicula": "Avengers: Endgame", "sala": 5, "horario": "4:00 PM", "formato": "4DX"},
        {"pelicula": "Los Juegos del Hambre", "sala": 4, "horario": "6:15 PM", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso", "sala": 2, "horario": "8:00 PM", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "9:30 PM", "formato": "3D"},
    ],
    "Domingo": [
        {"pelicula": "Resident Evil: Bienvenidos a Raccoon City", "sala": 3, "horario": "2:15 PM", "formato": "CXC"},
        {"pelicula": "Avengers: Endgame", "sala": 2, "horario": "4:30 PM", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre", "sala": 5, "horario": "6:00 PM", "formato": "3D"},
        {"pelicula": "Rápido y Furioso", "sala": 4, "horario": "7:45 PM", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 1, "horario": "9:00 PM", "formato": "Normal"},
    ],
}

# Asientos: una matriz 5x6 por cada función, guardada con la clave (día, sala).
# "." = libre, "X" = ocupado
asientos = {}
for dia in DIAS:
    for funcion in cartelera[dia]:
        clave = (dia, funcion["sala"])
        asientos[clave] = [["." for _ in range(COLUMNAS)] for _ in range(len(FILAS))]

# Nombres de quienes reservaron: (día, sala, asiento) -> nombre
reservas = {}


# ---------- Utilidades ----------

def pedir_dia():
    """Pide un día hasta que sea válido. Devuelve el nombre del día."""
    while True:
        print("\nDías disponibles:")
        for i, dia in enumerate(DIAS, start=1):
            print(f"  {i}. {dia}")
        entrada = input("Elige el día (1-7): ").strip()
        if entrada.isdigit() and 1 <= int(entrada) <= 7:
            return DIAS[int(entrada) - 1]
        print("Día inválido. Intenta de nuevo.")


def pedir_sala(dia):
    """Pide una sala de las que tienen función ese día. Devuelve la función."""
    funciones = cartelera[dia]
    while True:
        print(f"\nFunciones del {dia}:")
        for i, f in enumerate(funciones, start=1):
            print(f"  {i}. Sala {f['sala']} | {f['horario']} | {f['formato']} | {f['pelicula']}")
        entrada = input("Elige la función (1-5): ").strip()
        if entrada.isdigit() and 1 <= int(entrada) <= len(funciones):
            return funciones[int(entrada) - 1]
        print("Función inválida. Intenta de nuevo.")


def pedir_asiento():
    """Pide un asiento tipo C3. Devuelve (fila, columna) en índices 0-based."""
    while True:
        entrada = input("Asiento (ej. C3): ").strip().upper()
        if len(entrada) < 2:
            print("Formato inválido. Usa una letra y un número, ej. C3.")
            continue
        fila = entrada[0]
        resto = entrada[1:]
        if fila not in FILAS or not resto.isdigit():
            print("Asiento inválido. Filas de la A a la E, columnas del 1 al 6.")
            continue
        col = int(resto)
        if not (1 <= col <= COLUMNAS):
            print(f"Columna inválida. Solo hay del 1 al {COLUMNAS}.")
            continue
        return FILAS.index(fila), col - 1


def mostrar_asientos(dia, funcion):
    """Imprime la matriz de asientos con encabezados de fila y columna."""
    matriz = asientos[(dia, funcion["sala"])]
    print(f"\n--- Sala {funcion['sala']} | {funcion['horario']} | {funcion['formato']} ---")
    print(f"    {funcion['pelicula']}")
    print("    Pantalla al frente")
    print()
    print("     " + " ".join(str(c) for c in range(1, COLUMNAS + 1)))
    for i, fila in enumerate(FILAS):
        print(f"  {fila}  " + " ".join(matriz[i]))
    print("\n  . = libre    X = ocupado")


# ---------- Opciones del menú ----------

def ver_cartelera():
    dia = pedir_dia()
    print(f"\n===== Cartelera del {dia} =====")
    for f in cartelera[dia]:
        print(f"  Sala {f['sala']} | {f['horario']:>8} | {f['formato']:<6} | {f['pelicula']}")


def mostrar_asientos_menu():
    dia = pedir_dia()
    funcion = pedir_sala(dia)
    mostrar_asientos(dia, funcion)


def reservar():
    dia = pedir_dia()
    funcion = pedir_sala(dia)
    mostrar_asientos(dia, funcion)

    fila, col = pedir_asiento()
    matriz = asientos[(dia, funcion["sala"])]

    if matriz[fila][col] == "X":
        print("\nEse asiento ya está ocupado. Elige otro.")
        return

    nombre = input("Nombre de quien reserva: ").strip()
    if nombre == "":
        nombre = "Sin nombre"

    matriz[fila][col] = "X"
    codigo = f"{FILAS[fila]}{col + 1}"
    reservas[(dia, funcion["sala"], codigo)] = nombre

    print("\n===== Reserva confirmada =====")
    print(f"  Película: {funcion['pelicula']}")
    print(f"  Formato:  {funcion['formato']}")
    print(f"  Día:      {dia} - {funcion['horario']}")
    print(f"  Sala:     {funcion['sala']}")
    print(f"  Asiento:  {codigo}")
    print(f"  A nombre de: {nombre}")


def cancelar():
    dia = pedir_dia()
    funcion = pedir_sala(dia)
    mostrar_asientos(dia, funcion)

    fila, col = pedir_asiento()
    matriz = asientos[(dia, funcion["sala"])]
    codigo = f"{FILAS[fila]}{col + 1}"

    if matriz[fila][col] == ".":
        print("\nEse asiento está libre, no hay nada que cancelar.")
        return

    matriz[fila][col] = "."
    nombre = reservas.pop((dia, funcion["sala"], codigo), "Sin nombre")
    print(f"\nReserva cancelada. Asiento {codigo} (era de {nombre}) queda libre.")


def ver_disponibilidad():
    dia = pedir_dia()
    total_asientos = len(FILAS) * COLUMNAS

    print(f"\n===== Disponibilidad del {dia} =====")
    for f in cartelera[dia]:
        matriz = asientos[(dia, f["sala"])]
        ocupados = sum(fila.count("X") for fila in matriz)
        libres = total_asientos - ocupados
        porcentaje = (ocupados / total_asientos) * 100
        print(f"  Sala {f['sala']} | {f['horario']:>8} | {f['formato']:<6} | "
              f"libres: {libres:2} | ocupados: {ocupados:2} | {porcentaje:.0f}% ocupado")


# ---------- Menú principal ----------

def main():
    while True:
        print("\n===== CineMax - Sistema de Reservas =====")
        print("1. Ver cartelera de una función")
        print("2. Mostrar asientos de una función")
        print("3. Reservar asiento")
        print("4. Cancelar reserva")
        print("5. Ver disponibilidad")
        print("6. Salir")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            ver_cartelera()
        elif opcion == "2":
            mostrar_asientos_menu()
        elif opcion == "3":
            reservar()
        elif opcion == "4":
            cancelar()
        elif opcion == "5":
            ver_disponibilidad()
        elif opcion == "6":
            print("\nGracias por usar CineMax. ¡Hasta pronto!")
            break
        else:
            print("\nOpción inválida. Elige del 1 al 6.")

main()