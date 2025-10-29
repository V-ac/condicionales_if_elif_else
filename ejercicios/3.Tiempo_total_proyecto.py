"""
Camila está organizando un proyecto y necesita calcular el tiempo total necesario para concluir tres actividades: A, B y C. 
Sin embargo, si alguna actividad tiene un número de días negativo, el código debe avisar que los valores ingresados son inválidos y no calcular el total.

Escribe un programa que reciba el número de días de tres actividades y muestre el tiempo total del proyecto. 
Si algún valor es negativo, muestra un mensaje informando el error.


"""

actividadA = int(input('Informe los días para la actividad A: '))
actividadB = int(input('Informe los días para la actividad B: '))
actividadC = int(input('Informe los días para la actividad C: '))

if actividadA and actividadB and actividadC > 0:
    total_Tiempo = actividadA + actividadB + actividadC
    print(f"El tiempo total del proyecto es de {total_Tiempo} días.")
else:
    print('Error: Los días no pueden ser negativos')


"""

if actividad_A < 0 or actividad_B < 0 or actividad_C < 0:
    print("Error: Los días no pueden ser negativos.")
else:
    tiempo_total = actividad_A + actividad_B + actividad_C
    print(f"El tiempo total del proyecto es de {tiempo_total} días.")
"""