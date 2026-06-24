import itertools
import time

# ==============================================================================
# 1. PARAMETRIZACIÓN DEL ESCENARIO EXPANDIDO (10 NODOS)
# ==============================================================================
DEMANDAS_EXPANDIDAS = {
    1: 0,   # Cocina Central (Ate)
    2: 4,   # San Isidro
    3: 7,   # Miraflores - Sector Principal  ← CORREGIDO: 7 kg
    4: 3,   # Santiago de Surco
    5: 5,   # San Borja
    6: 2,   # La Molina
    7: 5,   # Miraflores - Sector Financiero
    8: 4,   # Miraflores - Sector Larcomar
    9: 3,   # Lince
    10: 2   # San Luis
}

CAPACIDAD_MAXIMA = 20

MATRIZ_TIEMPOS_EXP = [
    [0.0, 0.50, 0.55, 0.65, 0.45, 0.40, 0.56, 0.58, 0.35, 0.25],
    [0.50, 0.0, 0.20, 0.35, 0.25, 0.45, 0.18, 0.22, 0.15, 0.30],
    [0.55, 0.20, 0.0, 0.30, 0.20, 0.40, 0.05, 0.08, 0.18, 0.35],
    [0.65, 0.35, 0.30, 0.0, 0.25, 0.30, 0.32, 0.28, 0.40, 0.42],
    [0.45, 0.25, 0.20, 0.25, 0.0, 0.35, 0.22, 0.24, 0.30, 0.20],
    [0.40, 0.45, 0.40, 0.30, 0.35, 0.0, 0.42, 0.38, 0.50, 0.35],
    [0.56, 0.18, 0.05, 0.32, 0.22, 0.42, 0.0, 0.04, 0.16, 0.33],
    [0.58, 0.22, 0.08, 0.28, 0.24, 0.38, 0.04, 0.0, 0.20, 0.36],
    [0.35, 0.15, 0.18, 0.40, 0.30, 0.50, 0.16, 0.20, 0.0, 0.18],
    [0.25, 0.30, 0.35, 0.42, 0.20, 0.35, 0.33, 0.36, 0.18, 0.0]
]

USA_PEAJE_EXP = [
    [0, 0, 0, 1, 0, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]

MAPA_DISTRITOS_EXP = {
    1: "Cocina Central (Ate)",
    2: "San Isidro",
    3: "Miraflores - Sector Principal",
    4: "Santiago de Surco",
    5: "San Borja",
    6: "La Molina",
    7: "Miraflores - Sector Financiero",
    8: "Miraflores - Sector Larcomar",
    9: "Lince",
    10: "San Luis"
}

# ==============================================================================
# FUNCIONES AUXILIARES
# ==============================================================================
def calcular_tiempo_efectivo(origen, destino, hora_actual):
    tiempo_base = MATRIZ_TIEMPOS_EXP[origen - 1][destino - 1]
    if 12.0 <= hora_actual <= 15.0:
        return tiempo_base * 1.60
    return tiempo_base

def verificar_peaje(origen, destino):
    if USA_PEAJE_EXP[origen - 1][destino - 1] == 1:
        return 7.50
    return 0.0

# ==============================================================================
# 2. FUERZA BRUTA (solo para demostrar colapso combinatorio)
# ==============================================================================
def resolver_fuerza_bruta(clientes):
    mejor_ruta = None
    menor_tiempo_total = float('inf')
    costo_peaje_optimo = 0.0

    for permutacion in itertools.permutations(clientes):
        ruta_valida = True
        carga_actual = 0
        costo_peaje_actual = 0.0
        nodo_anterior = 1
        hora_reloj = 12.0

        for nodo in permutacion:
            carga_actual += DEMANDAS_EXPANDIDAS[nodo]
            if carga_actual > CAPACIDAD_MAXIMA:
                ruta_valida = False
                break

            tiempo_viaje = calcular_tiempo_efectivo(nodo_anterior, nodo, hora_reloj)
            costo_peaje_actual += verificar_peaje(nodo_anterior, nodo)
            hora_reloj += tiempo_viaje

            if hora_reloj < 13.0:
                hora_reloj = 13.0
            if hora_reloj > 15.0:
                ruta_valida = False
                break

            nodo_anterior = nodo

        if ruta_valida:
            costo_peaje_actual += verificar_peaje(nodo_anterior, 1)
            tiempo_retorno = calcular_tiempo_efectivo(nodo_anterior, 1, hora_reloj)
            tiempo_total = (hora_reloj + tiempo_retorno) - 12.0
            if tiempo_total < menor_tiempo_total:
                menor_tiempo_total = tiempo_total
                mejor_ruta = [1] + list(permutacion) + [1]
                costo_peaje_optimo = costo_peaje_actual

    return mejor_ruta, menor_tiempo_total, costo_peaje_optimo

# ==============================================================================
# 3. ALGORITMO VORAZ CON SOPORTE MULTI-FLOTA O(n²)
# ==============================================================================
def resolver_algoritmo_voraz(clientes):
    clientes_no_visitados = list(clientes)
    ruta_final = [1]
    nodo_actual = 1
    hora_reloj = 12.0
    carga_actual = 0
    costo_peaje_total = 0.0
    tiempo_total_flota = 0.0
    unidades_despachadas = 1
    # Registrar qué nodos visitó cada unidad para trazabilidad correcta
    rutas_por_unidad = [[1]]

    while clientes_no_visitados:
        mejor_siguiente = None
        menor_tiempo_transito = float('inf')
        flag_encontrado = False

        for candidato in clientes_no_visitados:
            if carga_actual + DEMANDAS_EXPANDIDAS[candidato] <= CAPACIDAD_MAXIMA:
                tiempo_estimado = calcular_tiempo_efectivo(nodo_actual, candidato, hora_reloj)
                llegada_estimada = hora_reloj + tiempo_estimado
                if llegada_estimada < 13.0:
                    llegada_estimada = 13.0  # CORRECCIÓN: espera apertura ventana

                if llegada_estimada <= 15.0:
                    if tiempo_estimado < menor_tiempo_transito:
                        menor_tiempo_transito = tiempo_estimado
                        mejor_siguiente = candidato
                        flag_encontrado = True

        if not flag_encontrado:
            # CORRECCIÓN trazabilidad: cerrar unidad actual antes de abrir nueva
            costo_peaje_total += verificar_peaje(nodo_actual, 1)
            tiempo_retorno = calcular_tiempo_efectivo(nodo_actual, 1, hora_reloj)
            tiempo_total_flota += (hora_reloj + tiempo_retorno) - 12.0

            rutas_por_unidad[-1].append(1)  # Cerrar ruta unidad actual
            ruta_final.append(1)

            # Nueva unidad motorizada
            nodo_actual = 1
            carga_actual = 0
            hora_reloj = 12.0
            unidades_despachadas += 1
            rutas_por_unidad.append([1])  # Abrir nueva ruta
        else:
            costo_peaje_total += verificar_peaje(nodo_actual, mejor_siguiente)
            hora_reloj += menor_tiempo_transito

            # CORRECCIÓN: espera si llega antes de apertura
            if hora_reloj < 13.0:
                hora_reloj = 13.0

            ruta_final.append(mejor_siguiente)
            rutas_por_unidad[-1].append(mejor_siguiente)
            carga_actual += DEMANDAS_EXPANDIDAS[mejor_siguiente]
            clientes_no_visitados.remove(mejor_siguiente)
            nodo_actual = mejor_siguiente

    # Cierre última unidad
    costo_peaje_total += verificar_peaje(nodo_actual, 1)
    tiempo_retorno = calcular_tiempo_efectivo(nodo_actual, 1, hora_reloj)
    tiempo_total_flota += (hora_reloj + tiempo_retorno) - 12.0
    ruta_final.append(1)
    rutas_por_unidad[-1].append(1)

    return ruta_final, tiempo_total_flota, costo_peaje_total, unidades_despachadas, rutas_por_unidad

# ==============================================================================
# 4. MÓDULO DE PRUEBA DE ESTRÉS Y DEMOSTRACIÓN DE COLAPSO
# ==============================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("   PRUEBA DE ESTRÉS: ESCENARIO EXPANDIDO 9 CLIENTES - LIMA")
    print("=" * 70)

    clientes_totales = [2, 3, 4, 5, 6, 7, 8, 9, 10]
    n = len(clientes_totales)
    factorial_n = 1
    for i in range(1, n + 1):
        factorial_n *= i

    print(f"\nClientes corporativos: N = {n}")
    print(f"Demanda total del escenario: {sum(DEMANDAS_EXPANDIDAS[c] for c in clientes_totales)} kg")

    # ------------------------------------------------------------------
    # DEMOSTRACIÓN DE COLAPSO: Fuerza Bruta con N=9
    # ------------------------------------------------------------------
    print("\n" + "-" * 70)
    print("[DEMOSTRACIÓN DE COLAPSO COMBINATORIO - FUERZA BRUTA O(n!)]")
    print(f" -> Permutaciones a evaluar: {n}! = {factorial_n:,} combinaciones")
    print(f" -> Estimación: si FB tarda ~0.30 ms con N=5 (120 rutas),")
    print(f"    con N=9 ({factorial_n:,} rutas) tardaría ~{0.30 * factorial_n / 120:.0f} ms = {0.30 * factorial_n / 120 / 1000:.1f} segundos")
    print(f" -> Ejecutando Fuerza Bruta con N=9... (puede tardar varios segundos)")

    t0_fb = time.perf_counter()
    r_fb, t_fb, p_fb = resolver_fuerza_bruta(clientes_totales)
    t1_fb = time.perf_counter()
    cpu_fb = (t1_fb - t0_fb) * 1000

    print(f" -> Tiempo de Cómputo CPU real: {cpu_fb:.2f} ms ({cpu_fb/1000:.3f} segundos)")
    if r_fb:
        print(f" -> Ruta óptima encontrada con tiempo: {t_fb:.2f} horas")
    else:
        print(" -> No se encontró ruta válida que cumpla todas las restricciones")

    # ------------------------------------------------------------------
    # Algoritmo Voraz con N=9
    # ------------------------------------------------------------------
    print("\n" + "-" * 70)
    print("[ALGORITMO VORAZ HEURÍSTICO O(n²) - ESCENARIO EXPANDIDO]")

    t0_vz = time.perf_counter()
    r_vz, t_vz, p_vz, motos, rutas_unidades = resolver_algoritmo_voraz(clientes_totales)
    t1_vz = time.perf_counter()
    cpu_vz = (t1_vz - t0_vz) * 1000

    print(f" -> Unidades motorizadas despachadas: {motos} vehículos")
    print(f" -> Tiempo acumulado consolidado de la flota: {t_vz:.2f} horas")
    print(f" -> Gasto financiero consolidado de peajes: S/. {p_vz:.2f}")
    print(f" -> Tiempo de Cómputo CPU: {cpu_vz:.4f} ms")

    # CORRECCIÓN: trazabilidad correcta por unidad
    print("\nTRAZABILIDAD LOGÍSTICA POR UNIDAD MOTORIZADA:")
    for idx, ruta_unidad in enumerate(rutas_unidades, 1):
        carga = 0
        print(f"\n  --- Unidad Motorizada N° {idx} ---")
        for nodo in ruta_unidad:
            carga += DEMANDAS_EXPANDIDAS[nodo]
            estado = f"Pedido: {DEMANDAS_EXPANDIDAS[nodo]} kg | Carga acumulada: {carga} kg"
            if nodo == 1 and ruta_unidad.index(nodo) == len(ruta_unidad) - 1:
                print(f"  * [RETORNO] {MAPA_DISTRITOS_EXP[nodo]}")
            elif nodo == 1:
                print(f"  * [BASE] {MAPA_DISTRITOS_EXP[nodo]}")
            else:
                print(f"  * {MAPA_DISTRITOS_EXP[nodo]} | {estado}")

    # ------------------------------------------------------------------
    # Tabla comparativa final
    # ------------------------------------------------------------------
    print("\n" + "=" * 70)
    print("TABLA COMPARATIVA DE ESCALABILIDAD")
    print("=" * 70)
    factor_velocidad = cpu_fb / cpu_vz if cpu_vz > 0 else 0
    print(f" {'Métrica':<40} {'FB (N=9)':>12} {'Voraz (N=9)':>12}")
    print(f" {'-'*64}")
    print(f" {'Permutaciones/iteraciones evaluadas':<40} {factorial_n:>12,} {n**2:>12,}")
    print(f" {'Tiempo de cómputo CPU (ms)':<40} {cpu_fb:>12.2f} {cpu_vz:>12.4f}")
    print(f" {'Tiempo operativo de ruta (horas)':<40} {t_fb if t_fb < float('inf') else 'N/A':>12} {t_vz:>12.2f}")
    print(f" {'Costo de peajes (S/.)':<40} {p_fb:>12.2f} {p_vz:>12.2f}")
    print(f" {'Unidades motorizadas requeridas':<40} {'1':>12} {motos:>12}")
    print(f"\n -> El Voraz procesó el escenario {factor_velocidad:.0f}x más rápido que la Fuerza Bruta")
    print("=" * 70)