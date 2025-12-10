# Programa de ventas en un restaurante

# Lista del menú con 10 productos (nombre y precio)
menu = [
["1. Hamburguesa", 120],
["2. Pizza", 150],
["3. Hot Dog", 90],
["4. Sandwich", 110],
["5. Refresco", 50],
["6. Café", 40],
["7. Helado", 70],
["8. Ensalada", 130],
["9. Papas fritas", 80],
["10. Jugo natural", 60]
]

# Lista para guardar las ventas (número de producto vendido)
ventas = []

def mostrar_menu(): 
 print("\n--- MENÚ DEL RESTAURANTE ---")
for producto in menu:
 print(f"{producto[0]} - ${producto[1]}")
print("0. Finalizar ventas")
def capturar_venta():
    while True:
        try:
            opcion = int(input("Seleccione el número del producto (0 para terminar): "))
            if 0 <= opcion <= 10:
                return opcion
            else:
             print("Opción inválida. Intente de nuevo.")
        except ValueError:
            print("Ingrese un número válido.")

def mostrar_resumen():
    print("\n--- RESUMEN DE VENTAS ---")
    total_ventas = 0
    
    for i in range(10):
        cantidad = ventas.count(i + 1)
        if cantidad > 0:
            nombre = menu[i][0][3:]         # quitar el número y el punto del nombre
            precio = menu[i][1]
            subtotal = cantidad * precio
            total_ventas += subtotal
            print(f"{nombre}: { cantidad} ventas - Total ${subtotal}")
    
    print(f"\n TOTAL GENERAL DE VENTAS: ${total_ventas}")

# Programa principal
print("Bienvenido al sistema de ventas del restaurante")

while True:
    mostrar_menu()
    opcion = capturar_venta()
    if opcion == 0:
        break
    else:
        ventas.append(opcion)
        print("Venta registrada correctamente.")

mostrar_resumen()
print("\nGracias por usar el sistema.")