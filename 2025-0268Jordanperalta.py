import math

def calculadora():
    num1 = float(input("Introduce el primer número: "))
    num2 = float(input("Introduce el segundo número: "))

    print("\nOperaciones:")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Módulo")
    print("6. Raíz Cuadrada")
    print("7. Potencia")
    
    opcion = int(input("Selecciona una operación (1-7): "))

    if opcion == 1:
        print(f"Suma: {num1 + num2}")
    elif opcion == 2:
        print(f"Resta: {num1 - num2}")
    elif opcion == 3:
        print(f"Multiplicación: {num1 * num2}")
    elif opcion == 4:
        if num2 != 0:
            print(f"División: {num1 / num2}")
        else:
            print("Error: División por cero.")
    elif opcion == 5:
        print(f"Módulo: {num1 % num2}")
    elif opcion == 6:
        print(f"Raíz Cuadrada de {num1}: {math.sqrt(num1)}")
        print(f"Raíz Cuadrada de {num2}: {math.sqrt(num2)}")
    elif opcion == 7:
        print(f"{num1} elevado a {num2}: {math.pow(num1, num2)}")
    else:
        print("Opción no válida.")

calculadora()

#Tabla de multiplicar hasta N: Pide un numero por teclado y luego pide el limite de la tabla. Crea la tabla de multiplicar desde 1 hasta N para el numero en cuestión.
def tabla_multiplicar():
    numero = int(input("Introduce un número: "))
    limite = int(input("Introduce el límite de la tabla: "))

    print(f"\nTabla de multiplicar del {numero}:")
    for i in range(1, limite + 1):
        print(f"{numero} x {i} = {numero * i}")

tabla_multiplicar()

#Validation de contraseña: Crea un programa que permita validar una contraseña para ingresar a un área protegida. Pide el nombre del usuario y una contraseña, si es válida, muestra el mensaje: Bienvenido + NombreUsuario.
def validar_contraseña():
    usuario = input("Introduce tu nombre de usuario: ")
    contraseña = input("Introduce tu contrasea : ")

    # Cambia 'contraseña123' por la contraseña válida que desees
    if contraseña == "jordan123":
        print(f"Bienvenido {usuario}!")
    else:
        print("Contraseña incorrecta.")

validar_contraseña()

#El mayor de 3 numeros: Programa para validar cual es el numero mayor entre 3 números.
def mayor_de_tres():
    num1 = float(input("Introduce el primer número: "))
    num2 = float(input("Introduce el segundo número: "))
    num3 = float(input("Introduce el tercer número: "))

    mayor = max(num1, num2, num3)
    print(f"El número mayor es: {mayor}")

mayor_de_tres()

#Calculadora de Temperatura: Crea un programa que pida un valor en grados Farenheit y lo convierta a Celsius, y otra opción que pida Celsius y lo convierta a Fahrenheit
def calculadora_temperatura():
    print("Selecciona la conversión:")
    print("1. Fahrenheit a Celsius")
    print("2. Celsius a Fahrenheit")
    
    opcion = int(input("Selecciona una opción (1-2): "))

    if opcion == 1:
        fahrenheit = float(input("Introduce la temperatura en Fahrenheit: "))
        celsius = (fahrenheit - 32) * 5/9
        print(f"{fahrenheit}°F es igual a {celsius:.2f}°C")
    elif opcion == 2:
        celsius = float(input("Introduce la temperatura en Celsius: "))
        fahrenheit = (celsius * 9/5) + 32
        print(f"{celsius}°C es igual a {fahrenheit:.2f}°F")
    else:
        print("Opción no válida.")

calculadora_temperatura()

#jordan peralta alejo 2025-0268
