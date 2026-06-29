import json

ARCHIVO_ALUMNOS = "alumnos.json"

def cargar_datos():
    """
    Lee los datos desde alumnos.json. 
    Si el archivo no existe, lo inicializa creando uno vacío.
    """
    # Uso el gestor de contexto 'with' para un manejo seguro
    # Uso el modo 'a+' para abrir en modo lectura/anexado (crea el archivo si no existe)
    with open(ARCHIVO_ALUMNOS, 'a+') as archivo:
        # Al usar 'a+', movemos el puntero al inicio (0) para poder leerlo
        archivo.seek(0)
        contenido = archivo.read()
        
        if contenido == "":
            datos = {}
        else:
            # Volvemos al inicio antes de que json lea el flujo de datos
            archivo.seek(0)
            datos = json.load(archivo)
            
    # Al salir del bloque 'with', Python cierra el archivo automáticamente
    return datos

def guardar_datos(alumnos):
    """
    Guarda el diccionario de alumnos en alumnos.json.
    """
    #Uso el gestor de contexto 'with' para la escritura
    #Uso el modo 'w' para sobrescribir el archivo con los datos actualizados
    with open(ARCHIVO_ALUMNOS, 'w') as archivo:
        # Convertimos el diccionario de Python a formato JSON
        json.dump(alumnos, archivo, indent=4)