
def calcular_estadisticas(alumnos):
    """
    Calcula y muestra métricas: total, promedio, mejor nota, aprobados y desaprobados.
    """
    if not alumnos:
        print("\nNo hay alumnos registrados para calcular estadísticas.")
        return

    total_alumnos = len(alumnos)
    suma_notas = 0
    aprobados = 0
    desaprobados = 0
    mayor_nota = -1
    alumno_mejor_nota = ""

    # Iteramos sobre el diccionario de alumnos
    for dni in alumnos:
        # Accedemos a los datos de cada alumno
        datos = alumnos[dni]
        nota = datos['nota']
        
        suma_notas += nota
        
        # Clasificación según consigna: Aprobado (>= 6), Desaprobado (< 6)
        if nota >= 6:
            aprobados += 1
        else:
            desaprobados += 1
        
        # Lógica para encontrar el alumno con mayor nota
        if nota > mayor_nota:
            mayor_nota = nota
            alumno_mejor_nota = f"{datos['nombre']} {datos['apellido']}"

    promedio = suma_notas / total_alumnos

    # Salida por consola 
    print("\n======== ESTADÍSTICAS ========")
    print(f"Cantidad total de alumnos: {total_alumnos}")
    print(f"Promedio de notas: {promedio:.2f}")
    print(f"Alumno con mejor nota: {alumno_mejor_nota} ({mayor_nota})")
    print(f"Cantidad de aprobados: {aprobados}")
    print(f"Cantidad de desaprobados: {desaprobados}")