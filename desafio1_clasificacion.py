# 1. ORDENAMOS
# Define el criterio para ordenar: puntos (descendente), diferencia de goles (descendente),
# goles a favor (descendente) y nombre (alfabético).
def criterio_orden(item):
    return (-item[1]['puntos'], -item[1]['df'], -item[1]['gf'], item[0])

# 2. RETOCAMOS LAS ESTADISTICAS
# Recibe los equipos y el resultado de un partido para un equipo específico.
# Actualiza puntos (3 por ganar, 1 por empatar), goles y diferencia.
def actualizar_equipo(equipos, nombre, gf, gc):
    if nombre not in equipos:
        equipos[nombre] = {'puntos': 0, 'gf': 0, 'gc': 0, 'df': 0}
    
    if gf > gc:
        equipos[nombre]['puntos'] += 3
    elif gf == gc:
        equipos[nombre]['puntos'] += 1
    
    equipos[nombre]['gf'] += gf
    equipos[nombre]['gc'] += gc
    equipos[nombre]['df'] = equipos[nombre]['gf'] - equipos[nombre]['gc']

# 3. LECTURA Y PROCESAMIENTO DEL ARCHIVO
# Verifica que el archivo exista antes de intentar procesarlo!!!
try:
    # Abre el archivo en modo lectura ('r')
    with open('partidos.txt', 'r', encoding='utf-8') as archivo:
        contenido = archivo.readlines()
    # El archivo se cierra automáticamente al salir del bloque 'with'
    
    #cambiar exception por otro tipo de error, usar exception para error no definido
    if len(contenido) == 0:
        raise OSError
    if len(contenido) < 7:
        raise IndexError
    
    equipos = {}
    
    
    # 4. ITERAMOS  
    # Recorre cada línea del archivo a partir de la línea 1.
    i = 1
    while i < len(contenido):
         
        datos = (contenido[i]).split()
        
        
        if len(datos) != 4:
            print(f"Error, linea {i} mal formateada")
            
            exit()
        
        if datos[0] == datos[1]:
            print(f"Error: un equipo no puede jugar contra sí mismo (línea {i})")
            exit()
            
        if int(datos[2]) < 0 or int(datos[3]) < 0 or int(datos[2]) > 20 or int(datos[3]) > 20:
            # No llega a entrar aca si no son numeros pero salta la exepcion
            raise ValueError
               
        
        actualizar_equipo(equipos, datos[0], int(datos[2]), int(datos[3]))
        actualizar_equipo(equipos, datos[1], int(datos[3]), int(datos[2]))
                
    
        i += 1
        


    # 5. ORDENAMOS DE LA TABLA
    # Ordena el diccionario de equipos convirtiéndolo a lista y aplicando el 'criterio_orden'
    tabla = sorted(equipos.items(), key=criterio_orden)
    
    if len(tabla) < 3:
        print("Error, no hay suficientes equipos para mostrar clasificacion")
        exit()
    if len(tabla) > 4:
        print("Error, el grupo tiene más de cuatro equipos")
        exit()

    # 6. SALIDA DE RESULTADOS
    # Imprime los clasificados y el tercero
    print("Clasificados:")
    print(tabla[0][0])
    print(tabla[1][0])

    print("Tercero:")
    print(tabla[2][0])
        
except FileNotFoundError:
    print("El archivo no se encontró")
except IndexError:
    print("El archivo tiene menos líneas de las esperadas")
except ValueError:
    print("El valor del gol no es un número del rango deseado")
except OSError:
    print("El archivo está vacío")
except Exception:
    print("Ocurrió un error indefinido")