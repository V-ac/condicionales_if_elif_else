"""
Estás desarrollando un pequeño juego. El usuario ingresa un número entero y el programa debe evaluar lo siguiente:

Si el número es divisible por 3 y 5, muestra: "¡Número mágico!"
Si solo es divisible por 3, muestra: "Divisible por 3"
Si solo es divisible por 5, muestra: "Divisible por 5"
Si no es divisible por ninguno, muestra: "No es un número mágico"
Este tipo de lógica es muy útil en juegos, validaciones o filtros.

"""

numero = int(input('Digite un número: '))

if numero%3 == 0 and numero%5 == 0:
    print('¡Número Mágico!')
elif numero%3 == 0:
    print('Divisioble por 3')
elif numero%5 == 0:
    print('Divisible por 5')
else:
    print('No es un número mágico')