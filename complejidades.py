import time
import sys
# Usar UTF-8 cuando la terminal lo admite, sin reemplazar stdout. Reemplazarlo
# impedía capturar la evidencia de ejecución al redirigir la salida a un archivo.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# ==============================================================================
# PROYECTO 1: LOGICA MATEMATICA - ANALISIS DE COMPLEJIDAD TEMPORAL
# Implementacion de algoritmos con complejidades:
# O(lg(n)), O(n), O(n*lg(n)), O(n^2), O(n^3), O(n^10), O(n!), O(2^n)
# ==============================================================================

# ------------------------------------------------------------------------------
# 1. O(lg(n)) - División sucesiva (Búsqueda Binaria)
# Relación de recurrencia: T(n) = T(n/2) + 1, T(1) = 1
# ------------------------------------------------------------------------------
def algoritmo_log_n(n):
    """Divide n entre 2 repetidamente. Operaciones: ⌊log₂(n)⌋"""
    count = 0
    i = n
    while i > 1:
        i = i // 2
        count += 1
    return count

# ------------------------------------------------------------------------------
# 2. O(n) - Recorrido lineal
# Relación de recurrencia: T(n) = T(n-1) + 1, T(1) = 1
# ------------------------------------------------------------------------------
def algoritmo_n(n):
    """Recorre n elementos una vez. Operaciones: n"""
    count = 0
    for i in range(n):
        count += 1
    return count

# ------------------------------------------------------------------------------
# 3. O(n*lg(n)) - Ordenamiento por mezcla
# Relacion de recurrencia (n potencia de 2): T(n) = 2T(n/2) + n, T(1) = 0
# ------------------------------------------------------------------------------
def algoritmo_n_log_n(n):
    """Ordena n elementos con Merge Sort y cuenta escrituras durante las mezclas."""
    def ordenar(datos):
        if len(datos) <= 1:
            return datos, 0

        mitad = len(datos) // 2
        izquierda, costo_izquierda = ordenar(datos[:mitad])
        derecha, costo_derecha = ordenar(datos[mitad:])
        mezclados = []
        i = j = 0

        while i < len(izquierda) and j < len(derecha):
            if izquierda[i] <= derecha[j]:
                mezclados.append(izquierda[i])
                i += 1
            else:
                mezclados.append(derecha[j])
                j += 1

        mezclados.extend(izquierda[i:])
        mezclados.extend(derecha[j:])
        return mezclados, costo_izquierda + costo_derecha + len(datos)

    _, count = ordenar(list(range(n, 0, -1)))
    return count

# ------------------------------------------------------------------------------
# 4. O(n^2) - Doble bucle anidado
# Relacion exacta del contador: T(n) = T(n-1) + 2n - 1, T(0) = 0
# ------------------------------------------------------------------------------
def algoritmo_n2(n):
    """Dos bucles anidados de n. Operaciones: n^2"""
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1
    return count

# ------------------------------------------------------------------------------
# 5. O(n^3) - Triple bucle anidado (Multiplicacion de matrices)
# Relacion exacta del contador: T(n) = T(n-1) + 3n^2 - 3n + 1, T(0) = 0
# ------------------------------------------------------------------------------
def algoritmo_n3(n):
    """Tres bucles anidados de n. Operaciones: n^3"""
    count = 0
    for i in range(n):
        for j in range(n):
            for k in range(n):
                count += 1
    return count

# ------------------------------------------------------------------------------
# 6. O(n^10) - Diez bucles anidados
# Relacion exacta del contador: T(n) = T(n-1) + n^10 - (n-1)^10, T(0) = 0
# ------------------------------------------------------------------------------
def algoritmo_n10(n):
    """Diez bucles anidados de n. Operaciones: n^10"""
    count = 0
    for i1 in range(n):
        for i2 in range(n):
            for i3 in range(n):
                for i4 in range(n):
                    for i5 in range(n):
                        for i6 in range(n):
                            for i7 in range(n):
                                for i8 in range(n):
                                    for i9 in range(n):
                                        for i10 in range(n):
                                            count += 1
    return count

# ------------------------------------------------------------------------------
# 7. O(n!) - Generacion de todas las permutaciones
# Relacion del número de permutaciones: T(n) = n*T(n-1), T(0) = 1
# ------------------------------------------------------------------------------
def algoritmo_factorial(n):
    """
    Genera todas las permutaciones de una lista de n elementos.
    La cantidad de permutaciones es n!, por lo que la complejidad es O(n!).
    Retorna el número de permutaciones generadas.
    """
    count = 0
    arr = list(range(n))

    def permutar(inicio):
        nonlocal count
        if inicio == len(arr):
            count += 1
            return
        for i in range(inicio, len(arr)):
            arr[inicio], arr[i] = arr[i], arr[inicio]
            permutar(inicio + 1)
            arr[inicio], arr[i] = arr[i], arr[inicio]

    permutar(0)
    return count

# ------------------------------------------------------------------------------
# 8. O(2^n) - Fibonacci recursivo
# Relacion de recurrencia: T(n) = T(n-1) + T(n-2) + 1, T(0) = T(1) = 1
# ------------------------------------------------------------------------------
def algoritmo_2n(n):
    """
    Calcula Fibonacci recursivamente sin memorizacion.
    Cada llamada genera dos llamadas mas -> complejidad O(2^n).
    Retorna el numero de llamadas recursivas realizadas.
    """
    llamadas = [0]

    def fibonacci(x):
        llamadas[0] += 1
        if x <= 1:
            return x
        return fibonacci(x - 1) + fibonacci(x - 2)

    fibonacci(n)
    return llamadas[0]


# ==============================================================================
# FUNCIÓN DE MEDICIÓN
# ==============================================================================
def medir(algoritmo, n):
    """Ejecuta el algoritmo una sola vez, midiendo tiempo y contando operaciones."""
    start = time.time()
    resultado = algoritmo(n)
    end = time.time()
    tiempo_ms = (end - start) * 1000
    return resultado, tiempo_ms


# ==============================================================================
# FUNCIÓN PRINCIPAL
# ==============================================================================
def main():
    print("=" * 80)
    print("PROYECTO 1: ANALISIS DE COMPLEJIDAD TEMPORAL")
    print("Logica Matematica, segundo ciclo")
    print("=" * 80)

    # --------------------------------------------------------------------------
    # Complejidades con tamaños estándar
    # --------------------------------------------------------------------------
    complejidades_rapidas = [
        ("O(lg(n))",    algoritmo_log_n,   [10, 100, 1000, 10000, 100000, 1000000]),
        ("O(n)",        algoritmo_n,       [10, 100, 1000, 10000, 100000, 1000000]),
        ("O(n*lg(n))",  algoritmo_n_log_n, [10, 100, 1000, 10000, 100000]),
        ("O(n^2)",      algoritmo_n2,      [10, 100, 500, 1000, 5000, 10000]),
        ("O(n^3)",      algoritmo_n3,      [10, 50, 100, 200, 500]),
    ]

    for nombre, algo, tamanos in complejidades_rapidas:
        print(f"\n{'=' * 80}")
        print(f"  COMPLEJIDAD: {nombre}")
        print(f"{'=' * 80}")
        print(f"  {'n':>10} | {'Operaciones':>20} | {'Tiempo (ms)':>15}")
        print(f"  {'-'*10}-+-{'-'*20}-+-{'-'*15}")

        for n in tamanos:
            resultado, tiempo = medir(algo, n)
            print(f"  {n:>10} | {resultado:>20} | {tiempo:>15.4f}")

    # --------------------------------------------------------------------------
    # O(n¹⁰) - Solo valores muy pequeños
    # --------------------------------------------------------------------------
    print(f"\n{'=' * 80}")
    print("  COMPLEJIDAD: O(n^10)")
    print(f"{'=' * 80}")
    print("  Nota: Extremadamente costosa. Solo viable para n <= 4.")
    print(f"  {'n':>10} | {'Operaciones':>20} | {'Tiempo (ms)':>15}")
    print(f"  {'-'*10}-+-{'-'*20}-+-{'-'*15}")

    for n in [2, 3, 4]:
        resultado, tiempo = medir(algoritmo_n10, n)
        print(f"  {n:>10} | {resultado:>20} | {tiempo:>15.4f}")

    # --------------------------------------------------------------------------
    # O(n!) - Permutaciones
    # --------------------------------------------------------------------------
    print(f"\n{'=' * 80}")
    print("  COMPLEJIDAD: O(n!)")
    print(f"{'=' * 80}")
    print("  Algoritmo: Generacion de todas las permutaciones de n elementos.")
    print("  Nota: n! crece mas rapido que 2^n. Solo viable para n <= 12.")
    print(f"  {'n':>10} | {'Permutaciones (n!)':>20} | {'Tiempo (ms)':>15}")
    print(f"  {'-'*10}-+-{'-'*20}-+-{'-'*15}")

    for n in [3, 5, 7, 8, 9, 10, 11]:
        resultado, tiempo = medir(algoritmo_factorial, n)
        print(f"  {n:>10} | {resultado:>20} | {tiempo:>15.4f}")

    # --------------------------------------------------------------------------
    # O(2ⁿ) - Fibonacci recursivo
    # --------------------------------------------------------------------------
    print(f"\n{'=' * 80}")
    print("  COMPLEJIDAD: O(2^n)")
    print(f"{'=' * 80}")
    print("  Algoritmo: Fibonacci recursivo sin memorizacion.")
    print("  Nota: Crece exponencialmente. Solo viable para n <= 35.")
    print(f"  {'n':>10} | {'Llamadas recursivas':>20} | {'Tiempo (ms)':>15}")
    print(f"  {'-'*10}-+-{'-'*20}-+-{'-'*15}")

    for n in [5, 10, 15, 20, 25, 30, 35]:
        resultado, tiempo = medir(algoritmo_2n, n)
        print(f"  {n:>10} | {resultado:>20} | {tiempo:>15.4f}")

    # --------------------------------------------------------------------------
    # Resumen
    # --------------------------------------------------------------------------
    print(f"\n{'=' * 80}")
    print("  RESUMEN: VERIFICACION NUMERICA DE COMPLEJIDADES")
    print(f"{'=' * 80}")
    print()
    print("  Complejidad   | n inicial / ops | n final / ops   | Crece como")
    print("  " + "-" * 78)

    datos = [
        ("O(lg n)",      algoritmo_log_n,   10, 20, "log2(n)"),
        ("O(n)",         algoritmo_n,       10, 20, "n"),
        ("O(n*lg n)",    algoritmo_n_log_n, 10, 20, "n*log2(n)"),
        ("O(n^2)",       algoritmo_n2,      10, 20, "n^2"),
        ("O(n^3)",       algoritmo_n3,      10, 20, "n^3"),
        ("O(n!)",        algoritmo_factorial, 10, 11, "n!"),
        ("O(2^n)",       algoritmo_2n,      10, 20, "2^n"),
    ]

    for nombre, algo, n1, n2, crece in datos:
        r1, _ = medir(algo, n1)
        r2, _ = medir(algo, n2)
        print(f"  {nombre:<15} | {n1:>3} / {r1:<8} | {n2:>3} / {r2:<9} | {crece}")

    print()
    print("=" * 80)
    print("FIN DEL ANALISIS")
    print("=" * 80)


if __name__ == "__main__":
    main()
