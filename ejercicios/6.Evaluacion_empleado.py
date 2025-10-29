"""
Una empresa evalúa a sus empleados con base en dos criterios:

Puntuación de desempeño (de 0 a 10)
Años trabajados
Reglas:

Si la puntuación es mayor o igual a 7:
Si trabajó más de 5 años: "Elegible para ascenso"
Si trabajó 5 años o menos: "Buen desempeño, sigue así"
Si la puntuación es menor a 7: "Necesita mejorar"
Crea un programa que reciba la puntuación y los años trabajados, y muestre el mensaje adecuado.


"""

puntuacion = float(input("Ingrese la puntuación del desempeño (0 a 10): "))
anios = int(input("Ingrese la cantidad de años trabajados: "))

if puntuacion >= 7:
    if anios > 5:
        print("Elegible para ascenso.")
    else:
        print("Buen desempeño, sigue así.")
else:
    print('Necesita mejorar')