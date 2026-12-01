# mini_ds

Mini librería de estructuras de datos y algoritmos hecha desde cero en Python, con pruebas de pytest.

## Estructuras

| Módulo | Operación | Complejidad |
|---|---|---|
| pila.py | push, pop, peek | O(1) |
| cola.py | enqueue | O(1) |
| cola.py | dequeue (con pop(0)) | O(n) |
| lista_enlazada.py | insertar_inicio | O(1) |
| lista_enlazada.py | buscar | O(n) |
| tabla_hash.py | insertar y buscar (promedio) | O(1) |
| tabla_hash.py | buscar (peor caso, todo choca) | O(n) |
| arbol.py | insertar y buscar (equilibrado) | O(log n) |
| arbol.py | buscar (peor caso, queda como lista) | O(n) |
| heap.py | minimo | O(1) |
| heap.py | insertar y extraer_min | O(log n) |

## Algoritmos

| Módulo | Algoritmo | Complejidad |
|---|---|---|
| ordenamientos.py | selection sort y bubble sort | O(n²) |
| ordenamientos.py | merge sort | O(n log n) |
| recursion.py | busqueda_binaria | O(log n) |
| grafo.py | bfs y dfs | O(n + a), cada nodo y cada arista |

## Cómo correr las pruebas
Con el entorno activo: `pytest`