# ============================================================
# Problema 5: Control de Horas Laborales Semanales
# Curso: Fundamentos de Programación - Código: 213022B_2204)
# Universidad Nacional Abierta y a Distancia (UNAD)
# Estudiante: Jennifer Alexandra Tellez Cruz
# ============================================================

# ----------------------------------------------------------
# Módulo 1: Función para clasificar la jornada laboral
# ----------------------------------------------------------
def clasificar_jornada(total_horas):
    """
    Clasifica la jornada laboral de un recurso según sus horas semanales.
    Parámetros:
        total_horas (float): Total de horas trabajadas en la semana.
    Retorna:
        str: "Sobretiempo" si supera las 40 horas, "Horario estándar" si no.
    """
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"


# ----------------------------------------------------------
# Módulo 2: Función para calcular el total de horas semanales
# ----------------------------------------------------------
def calcular_total_horas(fila):
    """
    Calcula la suma de horas trabajadas de lunes a viernes.
    Parámetros:
        fila (list): Fila de la matriz con formato
                     [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    Retorna:
        float: Total de horas trabajadas en la semana.
    """
    total = 0
    for i in range(1, 6):  # índices 1 a 5 corresponden a los días
        total = total + fila[i]
    return total


# ----------------------------------------------------------
# Módulo 3: Función para generar el informe
# ----------------------------------------------------------
def generar_informe(matriz):
    """
    Recorre la matriz de recursos y muestra el informe de horas y clasificación.
    Parámetros:
        matriz (list): Matriz con la información semanal de cada recurso.
    """
    print("=" * 60)
    print("     INFORME DE HORAS LABORALES SEMANALES")
    print("=" * 60)
    print(f"{'Nombre':<20} {'Total Horas':>12} {'Clasificación'}")
    print("-" * 60)

    for fila in matriz:
        nombre = fila[0]
        total = calcular_total_horas(fila)
        clasificacion = clasificar_jornada(total)
        print(f"{nombre:<20} {total:>12.1f} h   {clasificacion}")

    print("=" * 60)


# ----------------------------------------------------------
# Programa principal
# ----------------------------------------------------------

# Datos iniciales: matriz con 4 recursos
# Formato: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
matriz_horas = [
    ["Ana Torres",      8.0, 8.0, 9.0, 8.0, 8.0],
    ["Carlos Ruiz",     7.0, 7.0, 7.0, 7.0, 7.0],
    ["Maria Lopez",     9.0, 9.5, 8.0, 9.0, 9.0],
    ["Juan Perez",      8.0, 8.0, 8.0, 8.0, 8.0],
]

# Llamada al módulo de informe
generar_informe(matriz_horas)
