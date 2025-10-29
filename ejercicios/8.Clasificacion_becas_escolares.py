"""
Una escuela otorga becas según tres criterios:

Ingreso familiar mensual.
Promedio del estudiante.
Asistencia (en porcentaje).
Reglas:

Si el ingreso es menor a $1,500 y el promedio es mayor a 8.0 y la asistencia es al menos 90% → "Beca completa"
Si el ingreso es menor a $2,500 y promedio mayor a 7.0 y asistencia al menos 85% → "Media beca"
En otros casos → "No elegible para beca"

"""

ingreso = float(input('Digite el ingreso familiar mensual: '))
promedio = float(input('Digite el promedio del estudiante: '))
asistencia = float(input('Digite la asistencia del estudiante (en porcentaje): '))

"""if ingreso < 1500:
    if promedio > 8.0:
        if asistencia >= 90:
            print('Beca completa')
        else:
            print('No elegible para la beca')
    else: 
        print('No elegible para la beca')
elif ingreso < 2500 and ingreso >= 1500:
    if promedio > 7.0:
        if asistencia >= 85:
            print('Media beca completa')
        else:
            print('No elegible para la beca')
    else: 
        print('No elegible para la beca')
else:
    print('No elegible para la beca')
    """

if ingreso < 1500 and promedio > 8.0 and asistencia >= 90:
    print("Beca completa")
elif ingreso < 2500 and promedio > 7.0 and asistencia >= 85:
    print("Media beca")
else:
    print("No elegible para beca")
