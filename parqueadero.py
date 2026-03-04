capacidad = 10
carros = 5


print("¡Bienvenido/a!")
print(f"Actualmente en el parqueadero hay {carros} carros parqueados")
print(f"¿Desea 'ingresar' o 'sacar' un carro? Recuerde que la capacidad maxima del parqueadero es de {carros} carros")
opcion = input()

if opcion == "ingresar":
    cantidad = int(input("¿Cuántos carros desea ingresar?: "))

    if (carros + cantidad) <= capacidad:
        print("¡Ingreso exitoso!")
        print("Ahora hay " + str(carros + cantidad) + " carros parqueados")
    else:
        print("NO hay parqueaderos suficientes para la cantidad de carros ingresados")

elif opcion == "sacar":
    cantidad = int(input("¿Cuántos carros desea sacar?: "))

    if cantidad <= carros:
        carros -= cantidad
        print("¡Retiro exitoso!")
        print(f"Ahora hay {carros} carros parqueados")
    else:
        print("NO hay la cantidad de carros ingresados en el parqueadero")
else:
    print("¡Error! Debe escribir 'ingresar' o 'sacar' de acuerdo a lo que quiera realizar")
    exit