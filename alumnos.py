import archivos
import validaciones

def registrar_alumno(alumnos):
    dni = input("Ingrese DNI del alumno: ")
    
    # Usamos nuestra validación de duplicados
    if not validaciones.validar_dni(dni, alumnos):
        print("Error: El DNI ya existe.")
        return

    nombre = input("Nombre: ")
    apellido = input("Apellido: ")
    edad = int(input("Edad: "))
    nota = float(input("Nota: "))

    # Validamos edad y nota antes de guardar
    if not validaciones.validar_edad(edad):
        print("Error: Edad no válida.")
        return
    if not validaciones.validar_nota(nota):
        print("Error: Nota no válida.")
        return

    # Si todo está bien, guardamos en el diccionario
    alumnos[dni] = {
        "nombre": nombre,
        "apellido": apellido,
        "edad": edad,
        "nota": nota
    }
    
    # Persistimos los cambios
    archivos.guardar_datos(alumnos)
    print("Alumno registrado correctamente.")

def listar_alumnos(alumnos):
    print("\n--- Lista de Alumnos ---")
    for dni, datos in alumnos.items():
        print(f"DNI: {dni} | {datos['nombre']} {datos['apellido']} | Edad: {datos['edad']} | Nota: {datos['nota']}")

def buscar_alumno(alumnos, dni):
    if dni in alumnos:
        datos = alumnos[dni]
        print(f"\nAlumno encontrado: {datos['nombre']} {datos['apellido']}")
        print(f"Edad: {datos['edad']} | Nota: {datos['nota']}")
    else:
        print("Error: Alumno no encontrado.")

def modificar_alumno(alumnos, dni):
    if dni in alumnos:
        print("Modificando alumno...")
        alumnos[dni]['nombre'] = input("Nuevo nombre: ")
        alumnos[dni]['apellido'] = input("Nuevo apellido: ")
        alumnos[dni]['edad'] = int(input("Nueva edad: "))
        alumnos[dni]['nota'] = float(input("Nueva nota: "))
        archivos.guardar_datos(alumnos)
        print("Datos actualizados correctamente.")
    else:
        print("Error: No existe un alumno con ese DNI.")

def eliminar_alumno(alumnos, dni):
    if dni in alumnos:
        del alumnos[dni]
        archivos.guardar_datos(alumnos)
        print("Alumno eliminado correctamente.")
    else:
        print("Error: El DNI no existe.")