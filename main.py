
import archivos
import alumnos
import estadisticas

def menu():
    # Inicialización: cargamos los datos del JSON al arrancar el programa
    datos_alumnos = archivos.cargar_datos()
    
    while True:
        print("\n======== GESTIÓN DE ALUMNOS ========")
        print("1. Registrar alumno")
        print("2. Listar alumnos")
        print("3. Buscar alumno")
        print("4. Modificar alumno")
        print("5. Eliminar alumno")
        print("6. Ver estadísticas")
        print("7. Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            alumnos.registrar_alumno(datos_alumnos)
        elif opcion == "2":
            alumnos.listar_alumnos(datos_alumnos)
        elif opcion == "3":
            dni = input("Ingrese DNI a buscar: ")
            alumnos.buscar_alumno(datos_alumnos, dni)
        elif opcion == "4":
            dni = input("Ingrese DNI a modificar: ")
            alumnos.modificar_alumno(datos_alumnos, dni)
        elif opcion == "5":
            dni = input("Ingrese DNI a eliminar: ")
            alumnos.eliminar_alumno(datos_alumnos, dni)
        elif opcion == "6":
            estadisticas.calcular_estadisticas(datos_alumnos)
        elif opcion == "7":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida. Intente nuevamente.")

# Punto de entrada obligatorio del programa
if __name__ == "__main__":
    menu()