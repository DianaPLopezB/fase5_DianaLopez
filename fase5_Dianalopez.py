
# Programa para calcular y clasificar las horas trabajadas

# Matriz con los datos de los trabajadores
trabajadores = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 9, 9, 9, 9, 8],
    ["Laura", 7, 8, 8, 7, 8],
    ["Pedro", 10, 9, 9, 9, 9]
]

# Funcion para calcular las horas y clasificar la jornada
def calcular_jornada(trabajador):
    total_horas = sum(trabajador[1:6])

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_horas, clasificacion


# Mostrar el informe de resultados
print("INFORME DE HORAS TRABAJADAS")
print("------------------------------------------")

for trabajador in trabajadores:
    total, clasificacion = calcular_jornada(trabajador)

    print("Trabajador:", trabajador[0])
    print("Total de horas:", total)
    print("Clasificacion:", clasificacion)
    print("------------------------------------------")
