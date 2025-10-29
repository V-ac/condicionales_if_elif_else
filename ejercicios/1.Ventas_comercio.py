"""
Bruno gestiona un pequeño comercio y quiere saber qué producto tuvo el mejor desempeño de ventas el mes pasado. 
Registró la cantidad vendida de dos productos: manzanas y plátanos. Ahora, necesita escribir un programa que identifique y muestre cuál de ellos tuvo más ventas.

Crea un programa que reciba el número de ventas de los dos productos y muestre un mensaje indicando cuál de ellos vendió más. 
Si las cantidades son iguales, muestra un mensaje diciendo que hubo un empate.

"""

manzanas = input('Digite la cantidad de manzanas vendidas: ')
platanos = input('Digite la cantidad de plátanos vendidos: ')

if manzanas == platanos:
    print('Hubo un empate')
elif manzanas > platanos:
    print('Las manzanas tuvieron más ventas')
else:
    print('Los plátanos tuvieron más ventas')