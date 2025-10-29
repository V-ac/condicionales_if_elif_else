"""
Anna Júlia está creando un sistema para calcular el Índice de Masa Corporal (IMC) y proporcionar recomendaciones básicas. 
El programa debe recibir el peso y la altura de una persona y mostrar el valor del IMC, además de indicar si está por debajo del peso,
 con peso normal o por encima del peso. Crea un programa que reciba el peso (en kg) y la altura (en metros) y 
 calcule el IMC usando la fórmula: IMC = peso / (altura ** 2)Luego, muestra el valor del IMC y un mensaje indicando si está por debajo del peso 
 (IMC < 18.5), peso normal (18.5 <= IMC < 25) o por encima del peso (IMC >= 25).
"""

peso = float(input('Digite su peso (kg): '))
altura = float(input('Digite su altura (m): '))

imc = peso / (altura ** 2)

print('Su IMC es: %.2f' %(imc))
"""if(imc < 18.5):
    print('Esta bajo de peso')
elif( imc >= 18.5 and imc < 25):
    print('Tienes un peso normal')
else:
    print('Esta arriba de peso normal')"""


if imc < 18.5:
    print("Estás por debajo del peso.")
elif imc < 25:
    print("Tienes un peso normal.")
else:
    print("Estás por encima del peso.")