# sistema_turnos

import json
import os

ARCHIVO = "turnos.json"

# Cargar datos
def cargar_turnos():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r") as f:
            return json.load(f)
    return []

# Guardar datos
def guardar_turnos(turnos):
    with open(ARCHIVO, "w") as f:
        json.dump(turnos, f, indent=4)

# Agregar turno
def agregar_turno(turnos):
    nombre = input("Nombre: ")
    fecha = input("Fecha (YYYY-MM-DD): ")
    hora = input("Hora (HH:MM): ")

    turno = {
        "nombre": nombre,
        "fecha": fecha,
        "hora": hora
    }

    turnos.append(turno)
    guardar_turnos(turnos)
    print("Turno guardado.\n")

# Ver turnos
def ver_turnos(turnos):
    if not turnos:
        print("No hay turnos.\n")
        return

    for i, t in enumerate(turnos, 1):
        print(f"{i}. {t['nombre']} - {t['fecha']} {t['hora']}")
    print()

# Eliminar turno
def eliminar_turno(turnos):
    ver_turnos(turnos)
    try:
        num = int(input("Número a eliminar: "))
        if 1 <= num <= len(turnos):
            turnos.pop(num - 1)
            guardar_turnos(turnos)
            print("Turno eliminado.\n")
        else:
            print("Número inválido.\n")
    except:
        print("Error.\n")

# Menú
def menu():
    turnos = cargar_turnos()

    while True:
        print("=== SISTEMA DE TURNOS ===")
        print("1. Agregar")
        print("2. Ver")
        print("3. Eliminar")
        print("4. Salir")

        op = input("Opción: ")

        if op == "1":
            agregar_turno(turnos)
        elif op == "2":
            ver_turnos(turnos)
        elif op == "3":
            eliminar_turno(turnos)
        elif op == "4":
            break
        else:
            print("Opción inválida\n")

menu()