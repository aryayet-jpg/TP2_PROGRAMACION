def validar_dni(dni: str, diccionario_alumnos: dict) -> bool:
    """
    Verifica que el DNI no esté duplicado en el sistema.
    
    Parámetros:
    - dni (str): El DNI del alumno a registrar.
    - diccionario_alumnos (dict): El diccionario que contiene los alumnos actuales.
    
    Retorna:
    - bool: True si el DNI es válido (no existe), False si ya está registrado.
    """
    if dni in diccionario_alumnos:
        return False
    else:
        return True

def validar_edad(edad: int) -> bool:
    """
    Verifica que la edad del alumno sea un número positivo.
    
    Parámetros:
    - edad (int): La edad del alumno.
    
    Retorna:
    - bool: True si la edad es válida (mayor a 0), False en caso contrario.
    """
    if edad > 0:
        return True
    else:
        return False

def validar_nota(nota: float) -> bool:
    """
    Verifica que la nota final esté dentro del rango permitido (0 a 10).
    
    Parámetros:
    - nota (float): La nota obtenida por el alumno.
    
    Retorna:
    - bool: True si la nota es válida (entre 0 y 10 inclusive), False en caso contrario.
    """
    if nota >= 0 and nota <= 10:
        return True
    else:
        return False