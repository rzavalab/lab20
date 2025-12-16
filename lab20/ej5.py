def mostrar_menu():
    print("1. Agregar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Mostrar estudiante con mejor promedio")
    print("4. Buscar estudiante por nombre")
    print("5. Eliminar estudiante por nombre")
    print("6. Salir")


def agregar_estudiante(lista):
    nombre = input("Nombre: ")

    while True:
        try:
            edad = int(input("Edad: "))
            if edad > 0:
                break
            print("Edad inválida.")
        except ValueError:
            print("Ingrese un número válido.")

    while True:
        try:
            promedio = float(input("Promedio: "))
            if 0 <= promedio <= 20:
                break
            print("Promedio inválido (0-20).")
        except ValueError:
            print("Ingrese un número válido.")

    estudiante = {
        "nombre": nombre,
        "edad": edad,
        "promedio": promedio
    }

    lista.append(estudiante)
    print("Estudiante agregado correctamente.")


def mostrar_estudiantes(lista):
    if not lista:
        print("No hay estudiantes registrados.")
        return

    print("\nLISTA DE ESTUDIANTES:")
    for i, e in enumerate(lista, 1):
        print(f"{i}. Nombre: {e['nombre']}, Edad: {e['edad']}, Promedio: {e['promedio']}")


def mejor_promedio(lista):
    if not lista:
        print("No hay estudiantes.")
        return

    mejor = lista[0]
    for e in lista:
        if e["promedio"] > mejor["promedio"]:
            mejor = e

    print("\nEstudiante con mejor promedio:")
    print(mejor)


def buscar_por_nombre(lista):
    nombre = input("Nombre a buscar: ")

    for e in lista:
        if e["nombre"].lower() == nombre:
            print("Estudiante encontrado:", e)
            return

    print("Estudiante no encontrado.")


def eliminar_por_nombre(lista):
    nombre = input("Nombre a eliminar: ").strip().lower()

    for i, e in enumerate(lista):
        if e["nombre"].lower() == nombre:
            lista.pop(i)
            print("Estudiante eliminado.")
            return

    print("Estudiante no encontrado.")

estudiantes = []

while True:
    mostrar_menu()
    opcion = input("Seleccione una opción (1-6): ")

    if opcion == "1":
        agregar_estudiante(estudiantes)
    elif opcion == "2":
        mostrar_estudiantes(estudiantes)
    elif opcion == "3":
        mejor_promedio(estudiantes)
    elif opcion == "4":
        buscar_por_nombre(estudiantes)
    elif opcion == "5":
        eliminar_por_nombre(estudiantes)
    elif opcion == "6":
        print("Saliendo del programa...")
        break
    else:
        print("Opción inválida. Intente nuevamente.")
