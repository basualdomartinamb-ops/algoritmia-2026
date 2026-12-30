#FUNCION DE ORDENAMIENTO
def criterio_orden(item):
    # Diccionario que define la prioridad en caso de empate (L > R > C)
    prioridad = {"L": 3, "R": 2, "C": 1}
    # Retorna una tupla: primero evalúa la cantidad (item[1]) y luego la prioridad (para desempates!!)
    return (item[1], prioridad[item[0]])
    

#LECTURA DE ARCHIVO
try:
    # Intenta abrir el archivo 'penales.txt' en modo lectura ('r') con codificación UTF-8
    with open('penales.txt', 'r', encoding='utf-8') as archivo:
        # Lee el contenido del archivo, elimina espacios/tabulaciones/saltos de línea
        # y lo almacena en la variable 'contenido'
        contenido = "".join(archivo.read().split())
        # archivo.read() lee todo el contenido del archivo y devuelve un string
        # .split() separa el texto, elimina tabs, espacios y enters, y devuelve una lista ['L', 'R', 'R', 'C', 'L']
        # "".join(...): une todos los elementos de la lista, "" sin espacios.
        
    #VALIDACIÓN DE DATOS
    # Verifica si el archivo tiene más de 1000 caracteres y lanza un error si es así
    if len(contenido) > 1000:
        raise ValueError("La longitud del archivo es mayor a 1000 caracteres")
        
    # Verifica si el archivo está completamente vacío y lanza un error si es así
    if len(contenido) == 0:
        raise ValueError("El archivo está vacío")

    #PROCESAMIENTO Y CONTEO
    # Inicializa un diccionario para contar las ocurrencias de 'L', 'R' y 'C'
    Informe = {"L": 0,"R": 0,"C": 0}

    i = 0
    # Bucle para recorrer cada caracter del contenido leído del archivo
    while i < len(contenido):
        # Si el caracter actual es 'L', suma 1 al contador de 'L'
        if contenido[i] == 'L':
            Informe["L"] += 1
        # Si el caracter actual es 'R', suma 1 al contador de 'R'
        elif contenido[i] == 'R':
            Informe["R"] += 1
        # Si el caracter actual es 'C', suma 1 al contador de 'C'
        elif contenido[i] == 'C':
            Informe["C"] += 1
        # Si encuentra un caracter distinto a 'L', 'R' o 'C', lanza un error
        else:
            raise ValueError(f"Caracter invalido: {contenido[i]}")
        i += 1

    #RESULTADO 
    # Obtiene el elemento máximo del diccionario
    # Si hay empate en la cantidad, usa la función 'criterio_orden' para desempatar
    resultado = max(Informe.items(), key = criterio_orden)
    
    # Imprime la letra ganadora
    print(resultado[0])
    # Imprime la cantidad de veces que apareció dicha letra
    print(resultado[1])
    

#MANEJO DE ERRORES!
# Manejo de error: se ejecuta si el archivo 'penales.txt' no existe en la ruta
except FileNotFoundError:
    print("El archivo no se encontró")
# Manejo de error: se ejecuta si hay problemas a nivel del sistema operativo al leer
except OSError:
    print("Error. No se pudo leer el archivo")
# Manejo de error: atrapa las validaciones personalizadas lanzadas con 'raise ValueError'
except ValueError as e:
    print(f"Error de datos: {e}")
# Manejo de error: atrapa cualquier otra excepción inesperada
except Exception:
    print("Ocurrió un error indefinido")
