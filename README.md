# Proyecto 1 — Lógica Matemática

Implementación y verificación  de algoritmos que ejemplifican las complejidades, junto con la resolución formal de sus relaciones de recurrencia.

---

## Contenido

| Archivo | Descripción |
|---|---|
| [`complejidades.py`](./complejidades.py) | Implementa un algoritmo por cada complejidad, mide tiempo de ejecución y cuenta operaciones para distintos tamaños de `n`. |
| [`relaciones_recurrencia.txt`](./relaciones_recurrencia.txt) | Deducción matemática de cada relación de recurrencia mediante árbol de recurrencia, sustitución hacia atrás y ecuación característica. |

## Complejidades cubiertas

| Complejidad | Algoritmo | Relación de recurrencia | Método de resolución |
|---|---|---|---|
| `O(lg n)` | División sucesiva | `T(n) = T(n/2) + 1` | Árbol de recurrencia |
| `O(n)` | Recorrido lineal | `T(n) = T(n-1) + 1` | Sustitución hacia atrás |
| `O(n·lg n)` | Merge Sort | `T(n) = 2T(n/2) + n` | Árbol de recurrencia |
| `O(n²)` | Doble bucle anidado | `T(n) = T(n-1) + 2n - 1` | Sustitución hacia atrás |
| `O(n³)` | Triple bucle anidado | `T(n) = T(n-1) + 3n² - 3n + 1` | Sustitución hacia atrás |
| `O(n¹⁰)` | Diez bucles anidados | `T(n) = T(n-1) + n¹⁰ - (n-1)¹⁰` | Sustitución hacia atrás |
| `O(n!)` | Generación de permutaciones | `T(n) = n·T(n-1)` | Sustitución hacia atrás |
| `O(2ⁿ)` | Fibonacci recursivo | `T(n) = T(n-1) + T(n-2) + 1` | Ecuación característica |

## Cómo ejecutar

Requiere **Python 3** (no necesita librerías externas)

```bash
python complejidades.py
```

El programa imprime, para cada algoritmo, una tabla con el tamaño de entrada `n`, el número de operaciones contadas y el tiempo de ejecución en milisegundos. Al final se incluye un resumen comparativo que verifica el crecimiento esperado de cada complejidad.


