# Escribe un programa que pida al usuario que ingrese un número entero positivo. El programa debe mostrar todos los números del 1 hasta el número ingresado, uno por uno, utilizando un bucle while.
def mostrar_numeros():
    numero = int(input("Ingresa un número entero positivo: "))
    contador = 1

    while contador <= numero:
        print(contador)
        contador += 1

mostrar_numeros()

# Escribe un programa que imprima los números pares entre 1 y 20 (inclusive) utilizando un bucle for.
def imprimir_pares():
    print("Números pares entre 1 y 20:")
    for i in range(1, 21):
        if i % 2 == 0:
            print(i)

imprimir_pares()

# Escribe un programa que pida al usuario un número entero positivo. El programa debe contar cuántos dígitos tiene el número utilizando un bucle while.
def contar_digitos():
    numero = int(input("Ingresa un número entero positivo: "))
    contador = 0

    while numero > 0:
        numero //= 10
        contador += 1

    print(f"El número tiene {contador} dígitos.")

contar_digitos()

#Escribe un programa que calcule la suma de todos los números enteros del 1 al 100 utilizando un bucle for.
def suma_numeros():
    suma = 0
    for i in range(1, 101):
        suma += i
    print(f"La suma de los números del 1 al 100 es: {suma}")

suma_numeros()

#Escribe un programa que pida al usuario un número entero y luego imprima todos los números desde ese número hasta el 0 en orden descendente utilizando un bucle while
def imprimir_descendente():
    numero = int(input("Ingresa un número entero: "))
    
    while numero >= 0:
        print(numero)
        numero -= 1

imprimir_descendente()

#Escribe un programa que imprima la tabla de multiplicar de un número dado por el usuario, desde el 1 hasta el 10, utilizando un bucle for.
def tabla_multiplicar():
    numero = int(input("Ingresa un número para ver su tabla de multiplicar: "))
    
    print(f"Tabla de multiplicar del {numero}:")
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")

tabla_multiplicar()

#Escribe un programa que pida al usuario un número entero positivo y luego imprima todos los números impares desde 1 hasta el número ingresado utilizando un bucle while.
def imprimir_impares():
    numero = int(input("Ingresa un número entero positivo: "))
    contador = 1

    print("Números impares:")
    while contador <= numero:
        print(contador)
        contador += 2

imprimir_impares()

#Escribe un programa que imprima la serie de Fibonacci hasta el enésimo término, donde el valor de n lo ingresa el usuario, utilizando un bucle for.
def fibonacci():
    n = int(input("Ingresa el número de términos de la serie de Fibonacci: "))
    a, b = 0, 1

    print("Serie de Fibonacci:")
    for _ in range(n):
        print(a)
        a, b = b, a + b

fibonacci()

#Escribe un programa que pida al usuario un número y luego calcule su factorial utilizando un bucle while. El factorial de un número n es el producto de todos los números enteros desde 1 hasta n.
def calcular_factorial():
    numero = int(input("Ingresa un número entero: "))
    factorial = 1
    contador = 1

    while contador <= numero:
        factorial *= contador
        contador += 1

    print(f"El factorial de {numero} es: {factorial}")

calcular_factorial()

# Escribe un programa que pida al usuario ingresar una contraseña y repita la solicitud mientras la contraseña ingresada sea incorrecta. El programa debe continuar hasta que el usuario ingrese la contraseña correcta. Utiliza una estructura whilepara simular un do while.
def validar_contraseña():
    contraseña_correcta = "mi_contraseña"
    contraseña = ""

    while contraseña != contraseña_correcta:
        contraseña = input("Ingresa la contraseña: ")
        if contraseña != contraseña_correcta:
            print("Contraseña incorrecta. Intenta de nuevo.")

    print("¡Contraseña correcta!")

validar_contraseña()

