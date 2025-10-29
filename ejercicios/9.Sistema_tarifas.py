"""
Un sistema de transporte cobra según la edad del pasajero y la distancia recorrida:

Menores de 6 años: Viajan gratis.
De 6 a 18 años:
Hasta 20 km: $1.50
Más de 20 km: $2.50
Mayores de 18:
Hasta 20 km: $2.50
Más de 20 km: $4.00
Crea un programa que reciba la edad y distancia, y muestre el valor a pagar.

"""



edad = int(input('Ingrese su edad: '))
distancia = 0
if edad < 6:
    print('Pasajero viaja gratis')
else:
    distancia = int(input('Ingrese la distancia que va a recorrer: '))

    if edad >= 6 and edad <= 18:
        if distancia >= 1 and distancia <= 20:
            print('Pasajero tiene que pagar $1.50')
        else:
            print('Pasajero tiene que pagar $2.50')
    else:
        if distancia >= 1 and distancia <= 20:
            print('Pasajero tiene que pagar $2.50')
        else:
            print('Pasajero tiene que pagar $4.00')

"""


edad = int(input("Ingrese su edad: "))
distancia = float(input("Ingrese la distancia a recorrer (km): "))

if edad < 6:
    print("Viaje gratuito.")
elif edad <= 18:
    if distancia <= 20:
        print("Valor del pasaje: $1.50")
    else:
        print("Valor del pasaje: $2.50")
else:
    if distancia <= 20:
        print("Valor del pasaje: $2.50")
    else:
        print("Valor del pasaje: $4.00")

"""