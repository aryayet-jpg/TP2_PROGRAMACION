import json

ARCHIVO_ALUMNOS = "alumnos.json"

def cargar_datos():
    """
    Lee los datos desde alumnos.json. 
    Si el archivo no existe, lo inicializa creando uno vacío.
    """
    
    # Abrimos en modo 'a+' para asegurarnos de que exista y no se borre
    archivo = open(ARCHIVO_ALUMNOS, 'a+')
    archivo.seek(0)
    contenido = archivo.read()
    
    if contenido == "":
        datos = {}
    else:
        # Volvemos al inicio para leerlo correctamente
        archivo.seek(0)
        datos = json.load(archivo)
    
    archivo.close()
    return datos

def guardar_datos(alumnos):
    """
    Guarda el diccionario de alumnos en alumnos.json.
    """
    archivo = open(ARCHIVO_ALUMNOS, 'w')
    json.dump(alumnos, archivo, indent=4)
    archivo.close()