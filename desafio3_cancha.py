#Desafio numero 3 Copa algoritmia

# TAREA 1: Crear la cancha

"""
Genera la cancha de fútbol vacía como una matriz de 40 filas por 60 columnas
inicializada con puntos ('.') que representan el césped.
"""
def Generar_cancha():
    return([["." for x in range (60)]for x in range (40)])

"""
Imprime en la terminal la representación actual de la cancha.
"""
def Imprimir_cancha (cancha):
    print("\n".join(" ".join(fila) for fila in cancha))


# TAREA 2: Posicionar jugadores

"""
Valida que un jugador cumpla todas las reglas antes de entrar a la cancha:
límites geográficos, equipo correcto, rol válido, posición libre y control único del balón.
"""
def Validar_Jugador(jugador, lista_jugadores):
    if not (0 <= jugador["fila"] < 40 and 0 <= jugador["columna"] < 60):
        print(f"Error: La posición ({jugador['fila']}, {jugador['columna']}) esta fuera de la cancha.")
        return False
    
    if jugador["equipo"] not in ["A", "B"]:
        print(f"Error: Equipo {jugador['equipo']} no es valido (Debe ser 'A' o 'B').")
        return False
        
    roles_validos = ["arquero", "defensor", "mediocampista", "delantero"]
    if jugador["rol"] not in roles_validos:
        print(f"Error: Rol de {jugador['rol']} no es valido.")
        return False

    for j in lista_jugadores:
        if j["fila"] == jugador["fila"] and j["columna"] == jugador["columna"]:
            print(f"Error: La celda ({jugador['fila']}, {jugador['columna']}) ya esta ocupada por {j['nombre']}.")
            return False
            
    if jugador["tiene_pelota"]:
        for j in lista_jugadores:
            if j["tiene_pelota"]:
                print(f"Error: No se puede registrar a {jugador['nombre']} con la pelota. Ya la tiene {j['nombre']}.")
                return False

    return True

"""
Posiciona un jugador en la cancha y lo añade a la lista de jugadores si pasa todas las validaciones
y la celda no tiene un obstáculo 'X'.
"""
def posicionar_jugador(cancha, lista_jugadores, jugador):
    try:
        if cancha[jugador["fila"]][jugador["columna"]] == "X":
            print(f"Error: La posición ({jugador['fila']}, {jugador['columna']}) está bloqueada por un obstáculo 'X'.")
            return False
    except IndexError:
        pass  # Validar_Jugador avisa que está fuera de la cancha

    if Validar_Jugador(jugador, lista_jugadores):
        lista_jugadores.append(jugador)
        cancha[jugador["fila"]][jugador["columna"]] = jugador["equipo"]
        print(f"El jugador {jugador['nombre']} de ({jugador['equipo']}) fue agregado correctamente en ({jugador['fila']}, {jugador['columna']})!")
        return True
    return False

"""
Coloca un obstáculo estático representado por 'X' en la cancha si la celda está vacía y dentro de los límites.
"""
def colocar_obstaculo(cancha, fila, columna):
    if 0 <= fila < 40 and 0 <= columna < 60:
        if cancha[fila][columna] == ".":
            cancha[fila][columna] = "X"
            print(f"Obstáculo colocado en ({fila}, {columna}).")
            return True
        else:
            print("Error: No se puede colocar un obstáculo en una celda ocupada.")
    else:
        print("Error: Posición de obstáculo fuera de límites.")
    return False



# TAREA 3: Mover jugadores

"""
Calcula la nueva posición del jugador según la dirección y lo mueve si el destino es válido.
"""
def mover_jugador(cancha, lista_jugadores, nombre, direccion):
    jugador = None
    for j in lista_jugadores:
        if j["nombre"] == nombre:
            jugador = j
            break
    if jugador is None:
        print(f"Error: No se encontro al jugador '{nombre}'.")
        return False

    deltas = {
        "arriba":    (-1,  0),
        "abajo":     ( 1,  0),
        "izquierda": ( 0, -1),
        "derecha":   ( 0,  1)
    }
    if direccion not in deltas:
        print(f"Error: Direccion '{direccion}' no valida. Usar: arriba, abajo, izquierda, derecha.")
        return False

    df, dc = deltas[direccion]
    nueva_fila    = jugador["fila"]    + df
    nueva_columna = jugador["columna"] + dc

    if not (0 <= nueva_fila < 40 and 0 <= nueva_columna < 60):
        print(f"Movimiento invalido: {nombre} no puede moverse hacia {direccion} (fuera de la cancha).")
        return False

    celda = cancha[nueva_fila][nueva_columna]

    if celda == "X":
        print(f"Movimiento invalido: {nombre} no puede moverse hacia {direccion} (hay un obstaculo).")
        return False

    if celda in ("A", "B"):
        print(f"Movimiento invalido: {nombre} no puede moverse hacia {direccion} (celda ocupada por otro jugador).")
        return False

    cancha[jugador["fila"]][jugador["columna"]] = "."
    jugador["fila"]    = nueva_fila
    jugador["columna"] = nueva_columna
    cancha[nueva_fila][nueva_columna] = jugador["equipo"]
    print(f"{nombre} se movio hacia {direccion}. Nueva posicion: ({nueva_fila}, {nueva_columna}).")
    return True

# TAREA 4: Calcular distancia Manhattan a la pelota

"""
Identifica al jugador que posee el balón y calcula la distancia Manhattan de todos los demás hacia él.
"""
def calcular_distancias(lista_jugadores):
    portador = None
    for j in lista_jugadores:
        if j["tiene_pelota"]:
            portador = j
            break
    if portador is None:
        print("Error: Ningun jugador tiene la pelota.")
        return

    print(f"\n--- Distancias Manhattan a la pelota ({portador['nombre']}, pos ({portador['fila']}, {portador['columna']})) ---")

    distancias = []
    for j in lista_jugadores:
        if j["nombre"] == portador["nombre"]:
            continue
        dist = abs(j["fila"] - portador["fila"]) + abs(j["columna"] - portador["columna"])
        print(f"  {j['nombre']} ({j['equipo']}): distancia {dist}")
        distancias.append((dist, j["nombre"]))

    if not distancias:
        print("No hay otros jugadores en la cancha.")
        return

    min_dist = min(d for d, _ in distancias)
    mas_cercanos = [nombre for d, nombre in distancias if d == min_dist]
    print(f"Jugador(es) mas cercano(s) a la pelota: {', '.join(mas_cercanos)} (distancia: {min_dist})")

# TAREA 5: Detectar posibilidad de pase

"""
Analiza si hay un obstáculo ('X') o un jugador rival ('A' o 'B')
bloqueando el trayecto en línea recta entre el emisor y el receptor.
"""
def _hay_bloqueo_entre(cancha, lista_jugadores, portador, receptor):
    equipo_rival = "B" if portador["equipo"] == "A" else "A"

    if portador["fila"] == receptor["fila"]:
        fila = portador["fila"]
        col_min = min(portador["columna"], receptor["columna"]) + 1
        col_max = max(portador["columna"], receptor["columna"])
        for c in range(col_min, col_max):
            celda = cancha[fila][c]
            if celda == "X" or celda == equipo_rival:
                return True

    else:  # misma columna
        col = portador["columna"]
        fila_min = min(portador["fila"], receptor["fila"]) + 1
        fila_max = max(portador["fila"], receptor["fila"])
        for f in range(fila_min, fila_max):
            celda = cancha[f][col]
            if celda == "X" or celda == equipo_rival:
                return True

    return False

"""
Recorre los compañeros de equipo en línea recta y determina si la línea de pase está libre de bloqueos.
"""
def detectar_pases(cancha, lista_jugadores):
    portador = None
    for j in lista_jugadores:
        if j["tiene_pelota"]:
            portador = j
            break
    if portador is None:
        print("Error: Ningun jugador tiene la pelota.")
        return

    print(f"\n--- Pases posibles para {portador['nombre']} ({portador['equipo']}) ---")
    hubo_pase = False

    for j in lista_jugadores:
        if j["nombre"] == portador["nombre"]:
            continue
        if j["equipo"] != portador["equipo"]:
            continue
        misma_fila    = j["fila"]    == portador["fila"]
        misma_columna = j["columna"] == portador["columna"]
        if not misma_fila and not misma_columna:
            continue

        if _hay_bloqueo_entre(cancha, lista_jugadores, portador, j):
            print(f"  Pase bloqueado: {portador['nombre']} -> {j['nombre']} en ({j['fila']}, {j['columna']}).")
        else:
            print(f"  Pase posible:   {portador['nombre']} -> {j['nombre']} en ({j['fila']}, {j['columna']}).")
            hubo_pase = True

    if not hubo_pase:
        print("  No hay pases posibles para este jugador.")


# TAREA 6: Detectar camino libre al arco

"""
Revisa si los delanteros que están en su respectiva mitad ofensiva tienen
un tiro al arco libre de obstáculos y rivales en su misma fila.
"""
def detectar_camino_libre(cancha, lista_jugadores):
    print("\n--- Deteccion de camino libre al arco ---")

    delanteros = [j for j in lista_jugadores if j["rol"] == "delantero"]
    if not delanteros:
        print("No hay delanteros en la cancha.")
        return

    for j in delanteros:
        if j["equipo"] == "A":
            en_mitad_ofensiva = 30 <= j["columna"] <= 59
            arco_col          = 59
            rival             = "B"
        else:
            en_mitad_ofensiva = 0 <= j["columna"] <= 29
            arco_col          = 0
            rival             = "A"

        if not en_mitad_ofensiva:
            print(f"  {j['nombre']} ({j['equipo']}) NO tiene camino libre (no esta en mitad ofensiva, columna {j['columna']}).")
            continue

        fila = j["fila"]
        if j["equipo"] == "A":
            celdas_a_revisar = range(j["columna"] + 1, arco_col + 1)
        else:
            celdas_a_revisar = range(j["columna"] - 1, arco_col - 1, -1)

        bloqueado = False
        for c in celdas_a_revisar:
            celda = cancha[fila][c]
            if celda == "X" or celda == rival:
                bloqueado = True
                break

        if bloqueado:
            print(f"  {j['nombre']} ({j['equipo']}) NO tiene camino libre al arco (hay rivales u obstaculos en la fila).")
        else:
            print(f"  {j['nombre']} ({j['equipo']}) TIENE camino libre al arco rival.")


# HELPERS de consola: Hacen una interfaz linda para pedir los datos

"""
Pide los datos de un jugador por consola, construye el diccionario y llama a posicionar_jugador.
"""
def _pedir_jugador_por_consola(cancha, lista_jugadores):
    print("\n--- Agregar jugador ---")
    nombre  = input("Nombre: ").strip()
    equipo  = input("Equipo (A/B): ").strip().upper()
    rol     = input("Rol (arquero/defensor/mediocampista/delantero): ").strip().lower()
    try:
        fila    = int(input("Fila (0-39): "))
        columna = int(input("Columna (0-59): "))
    except ValueError:
        print("Error: Fila y columna deben ser numeros enteros.")
        return
    tiene_pelota = input("¿Tiene la pelota? (s/n): ").strip().lower() == "s"

    jugador = {
        "nombre":       nombre,
        "equipo":       equipo,
        "fila":         fila,
        "columna":      columna,
        "rol":          rol,
        "tiene_pelota": tiene_pelota
    }
    posicionar_jugador(cancha, lista_jugadores, jugador)

"""
Busca a un jugador por su nombre en la lista de jugadores y lo mueve en la dirección indicada si es posible.
"""
def _pedir_movimiento_por_consola(cancha, lista_jugadores):
    print("\n--- Mover jugador ---")
    nombre    = input("Nombre del jugador: ").strip()
    direccion = input("Direccion (arriba/abajo/izquierda/derecha): ").strip().lower()
    
    jugador = None
    for j in lista_jugadores:
        if j["nombre"] == nombre:
            jugador = j
            break
            
    if jugador is None:
        print(f"Error: No se encontró al jugador con nombre '{nombre}'.")
        return
        
    mover_jugador(cancha, lista_jugadores, nombre, direccion)

"""
Pide las coordenadas por consola para colocar un obstáculo 'X' en la cancha.
"""
def _pedir_obstaculo_por_consola(cancha):
    print("\n--- Colocar obstaculo ---")
    try:
        fila    = int(input("Fila (0-39): "))
        columna = int(input("Columna (0-59): "))
        colocar_obstaculo(cancha, fila, columna)
    except ValueError:
        print("Error: Ingresa numeros validos.")

"""
Imprime en pantalla la lista de todos los jugadores registrados actualmente con sus respectivos datos.
"""
def _listar_jugadores(lista_jugadores):
    if not lista_jugadores:
        print("No hay jugadores en la cancha.")
        return
    print("\n--- Jugadores en la cancha ---")
    for j in lista_jugadores:
        pelota = " [PELOTA]" if j["tiene_pelota"] else ""
        print(f"  {j['nombre']} | Equipo: {j['equipo']} | Rol: {j['rol']} | Pos: ({j['fila']}, {j['columna']}){pelota}")


# MENU PRINCIPAL

"""
Despliega el menú interactivo en consola y maneja las opciones seleccionadas por el usuario.
"""
def menu_principal(cancha, lista_jugadores):
    while True:
        print("\n========== LA CANCHA INTELIGENTE ==========")
        print("1. Agregar jugador")
        print("2. Colocar obstaculo")
        print("3. Mover jugador")
        print("4. Calcular distancias Manhattan a la pelota")
        print("5. Detectar pases posibles")
        print("6. Detectar camino libre al arco")
        print("7. Imprimir cancha")
        print("8. Listar jugadores")
        print("0. Salir")
        opcion = input("Elegí una opcion: ").strip()
        

        if   opcion == "1": _pedir_jugador_por_consola(cancha, lista_jugadores)
        elif opcion == "2": _pedir_obstaculo_por_consola(cancha)
        elif opcion == "3": _pedir_movimiento_por_consola(cancha, lista_jugadores)
        elif opcion == "4": calcular_distancias(lista_jugadores)
        elif opcion == "5": detectar_pases(cancha, lista_jugadores)
        elif opcion == "6": detectar_camino_libre(cancha, lista_jugadores)
        elif opcion == "7": Imprimir_cancha(cancha)
        elif opcion == "8": _listar_jugadores(lista_jugadores)
        elif opcion == "0":
            print("Saliendo...")
            break
        else:
            print("Opcion no valida.")


# INICIO DEL PROGRAMA

"""
Función principal que inicializa el estado del juego (cancha y lista de jugadores) y lanza la app.
"""
def main():
    cancha = Generar_cancha()
    lista_jugadores = []
    menu_principal(cancha, lista_jugadores)

if __name__ == "__main__":
    main()

