# =====================================================================
# DEMOSTRACIÓN PRÁCTICA: MATRICES
# Pregunta elegida: Respecto a las matrices en Python
# =====================================================================

# Definición de la matriz (Lista de listas)
curso = [
    ["Ana", "Juan", "Pedro"],    
    ["Lucía", "Diego", "Sofía"], 
    ["Marta", "Luis", "Elena"]   
]

# Demostración de las correctas (A, B, F) mediante acceso directo
print("--- Acceso directo a un alumno (Fila 1, Columna 1) ---")
alumno_especifico = curso[1][1]
print(f"El alumno es: {alumno_especifico}")

# 3. Demostración de la opción D mediante ciclos
print("\n--- Recorriendo la matriz completa con ciclos (Opción D falsa) ---")
for fila in curso:          
    for alumno in fila:     
        print(f"Alumno: {alumno}")

resultado = type(curso)
print(resultado)