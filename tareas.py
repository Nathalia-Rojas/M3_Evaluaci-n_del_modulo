import os
import json

ARCHIVO_TAREAS = "tareas.json"

def cargar_tareas():
    if os.path.exists(ARCHIVO_TAREAS):
        with open(ARCHIVO_TAREAS, "r") as archivo:
            return json.load(archivo)
    return []

def guardar_tareas(tareas):
    with open(ARCHIVO_TAREAS, "w") as archivo:
        json.dump(tareas, archivo, indent=4)

def agregar_tarea(tareas):
    descripcion = input("Escribe la descripción de la tarea: ")
    nueva_tarea = {"descripcion": descripcion, "completada": False}
    tareas.append(nueva_tarea)
    guardar_tareas(tareas)
    print("✔ Tarea agregada correctamente.")

def ver_tareas(tareas):
    if not tareas:
        print("No hay tareas registradas.")
        return

    print("\n--- Lista de Tareas ---")
    for i, tarea in enumerate(tareas, start=1):
        estado = "✔ Completada" if tarea["completada"] else "Pendiente"
        print(f"{i}. {tarea['descripcion']} - [{estado}]")
    print()

def marcar_completada(tareas):
    ver_tareas(tareas)
    if not tareas:
        return

    try:
        indice = int(input("Número de tarea a marcar como completada: "))
        if 1 <= indice <= len(tareas):
            tareas[indice - 1]["completada"] = True
            guardar_tareas(tareas)
            print("✔ Tarea marcada como completada.")
        else:
            print("Número inválido.")
    except ValueError:
        print("Debes ingresar un número.")

def eliminar_tarea(tareas):
    ver_tareas(tareas)
    if not tareas:
        return

    try:
        indice = int(input("Número de tarea a eliminar: "))
        if 1 <= indice <= len(tareas):
            tareas.pop(indice - 1)
            guardar_tareas(tareas)
            print("Tarea eliminada correctamente.")
        else:
            print("Número inválido.")
    except ValueError:
        print("Debes ingresar un número.")

def mostrar_menu():
    print("\n--- Gestor de Tareas ---")
    print("1. Agregar tarea")
    print("2. Ver tareas")
    print("3. Marcar tarea como completada")
    print("4. Eliminar tarea")
    print("5. Salir")

def main():
    tareas = cargar_tareas()

    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ")

        if opcion == "1":
            agregar_tarea(tareas)
        elif opcion == "2":
            ver_tareas(tareas)
        elif opcion == "3":
            marcar_completada(tareas)
        elif opcion == "4":
            eliminar_tarea(tareas)
        elif opcion == "5":
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida. Intenta nuevamente.")

if __name__ == "__main__":
    main()
