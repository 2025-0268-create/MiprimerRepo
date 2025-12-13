import os

def crear_archivo(nombre_archivo):
    with open(nombre_archivo, 'w') as archivo:
        archivo.write("")  # Crea un archivo vacío

def guardar_registros(nombre_archivo):
    with open(nombre_archivo, 'a') as archivo:
        nombre = input("Ingrese el nombre: ")
        matricula = input("Ingrese la matrícula: ")
        correo = input("Ingrese el correo: ")
        telefono = input("Ingrese el teléfono: ")
        
        archivo.write(f"NOMBRE: {nombre}\n")
        archivo.write(f"MATRICULA: {matricula}\n")
        archivo.write(f"CORREO: {correo}\n")
        archivo.write(f"TELEFONO: {telefono}\n\n")

def leer_archivo(nombre_archivo):
    if os.path.exists(nombre_archivo):
        with open(nombre_archivo, 'r') as archivo:
            contenido = archivo.read()
            print(contenido)
    else:
        print("El archivo no existe.")

def actualizar_nombre(nombre_archivo):
    if not os.path.exists(nombre_archivo):
        print("El archivo no existe.")
        return

    nombre_antiguo = input("Ingrese el nombre a actualizar: ")
    nombre_nuevo = input("Ingrese el nuevo nombre: ")

    with open(nombre_archivo, 'r') as archivo:
        lineas = archivo.readlines()

    with open(nombre_archivo, 'w') as archivo:
        for linea in lineas:
            if linea.startswith("NOMBRE:") and nombre_antiguo in linea:
                linea = f"NOMBRE: {nombre_nuevo}\n"
            archivo.write(linea)

def menu():
    nombre_archivo = "registros.txt"
    
    while True:
        print("\nMenu de Opciones:")
        print("1. Crear archivo")
        print("2. Guardar registros")
        print("3. Leer archivo")
        print("4. Actualizar nombre")
        print("5. Cerrar")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == '1':
            crear_archivo(nombre_archivo)
            print("Archivo creado.")
        elif opcion == '2':
            guardar_registros(nombre_archivo)
            print("Registros guardados.")
        elif opcion == '3':
            leer_archivo(nombre_archivo)
        elif opcion == '4':
            actualizar_nombre(nombre_archivo)
            print("Nombre actualizado.")
        elif opcion == '5':
            print("Cerrando el programa.")
            break
        else:
            print("Opción no válida. Intente de nuevo.")

if __name__ == "__main__":
    menu()
