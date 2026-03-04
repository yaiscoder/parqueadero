capacidad = 10
carros = 5

while True:
    print("¡Bienvenido/a!")
    print(f"Actualmente en el parqueadero hay {carros} carros parqueados")
    print(f"¿Desea 'ingresar' o 'sacar' un carro? Recuerde que la capacidad maxima del parqueadero es de {carros} carros")
    opcion = input()

    if opcion == "ingresar":
        if carros <= capacidad:
            carros += 1
            print("¡Ingreso exitoso!")
            print(f"Ahora hay {carros} carros parqueados")
        else:
            print("NO hay parqueaderos suficientes para la cantidad de carros ingresados")

    elif opcion == "sacar":
        carros -= 1
        print("¡Retiro exitoso!")
        print(f"Ahora hay {carros} carros parqueados")

    else:       
       print("¡Error! Debe escribir 'ingresar' o 'sacar' de acuerdo a lo que quiera realizar")
    exit

