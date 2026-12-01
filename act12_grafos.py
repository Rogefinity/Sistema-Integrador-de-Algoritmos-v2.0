import time
import tracemalloc
import heapq

def measure_performance(func, *args):
    tracemalloc.start()
    t0 = time.perf_counter()
    ruta, costo = func(*args)
    t1 = time.perf_counter()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return ruta, costo, (t1 - t0) * 1000, peak / 1024

def bfs(grafo, inicio, objetivo):
    """
    Búsqueda en Anchura (BFS).
    Explora nivel por nivel y devuelve la ruta continua más corta en número de aristas.
    """
    # La cola guarda tuplas de: (nodo_actual, ruta_hasta_ahora, costo_acumulado)
    cola = [(inicio, [inicio], 0)]
    visitados = set([inicio])
    
    while cola:
        nodo, ruta, costo = cola.pop(0)
        
        if nodo == objetivo:
            return ruta, costo
            
        for vecino, peso in grafo.get(nodo, []):
            if vecino not in visitados:
                visitados.add(vecino)
                cola.append((vecino, ruta + [vecino], costo + peso))
                
    return [], 0

def greedy(grafo, heuristica, inicio, objetivo):
    """
    Búsqueda Voraz (Greedy).
    En cada paso elige el vecino más "barato" basado únicamente en el costo de la arista.
    """
    actual = inicio
    ruta = [inicio]
    visitados = set([inicio])
    costo_total = 0
    
    while actual != objetivo:
        vecinos = grafo.get(actual, [])
        if not vecinos:
            return [], 0  # Callejón sin salida
            
        siguiente = None
        min_peso = float('inf')
        peso_camino = 0
        
        for vecino, peso in vecinos:
            if vecino not in visitados:
                # Greedy: se guía por el menor peso inmediato
                if peso < min_peso:
                    min_peso = peso
                    siguiente = vecino
                    peso_camino = peso
                    
        if not siguiente:
            return [], 0  # No hay vecinos no visitados
            
        ruta.append(siguiente)
        visitados.add(siguiente)
        costo_total += peso_camino
        actual = siguiente
        
    return ruta, costo_total

def a_star(grafo, heuristica, inicio, objetivo):
    """
    Algoritmo A* (Estrella).
    Combina el costo acumulado (g) con una heurística (h) para encontrar la ruta óptima.
    """
    # Cola de prioridad guarda: (costo_f, costo_g, nodo_actual, ruta_hasta_ahora)
    # Asumimos heurística = 0 para todos los nodos si no se proporciona (comportamiento de Dijkstra)
    pq = [(heuristica.get(inicio, 0), 0, inicio, [inicio])]
    visitados = set()
    
    while pq:
        f, g, nodo, ruta = heapq.heappop(pq)
        
        if nodo == objetivo:
            return ruta, g
            
        if nodo not in visitados:
            visitados.add(nodo)
            for vecino, peso in grafo.get(nodo, []):
                if vecino not in visitados:
                    nuevo_g = g + peso
                    nuevo_f = nuevo_g + heuristica.get(vecino, 0)
                    heapq.heappush(pq, (nuevo_f, nuevo_g, vecino, ruta + [vecino]))
                    
    return [], 0

def comparar_grafos_custom(grafo, heuristica, inicio, objetivo, algoritmos):
    """
    Controlador principal que sanitiza las entradas, ejecuta el algoritmo solicitado
    y recopila las métricas de rendimiento (Tiempo y Memoria) para la respuesta de la API.
    """
    # 1. Sanitización estricta: convertir todo a mayúsculas para que no se pierda al buscar el nodo
    inicio = inicio.strip().upper()
    objetivo = objetivo.strip().upper()
    
    # 2. Si el usuario no mandó heurística, inicializamos un diccionario vacío
    if heuristica is None:
        heuristica = {}
        
    resultados = []
    
    # 3. Ejecución del algoritmo correspondiente con medición de rendimiento
    if "bfs" in algoritmos:
        ruta, costo, t, mem = measure_performance(bfs, grafo, inicio, objetivo)
        resultados.append({
            "algoritmo": "BFS (Anchura)", 
            "ruta": ruta, 
            "tiempo_ms": round(t, 4), 
            "memoria_kb": round(mem, 4), 
            "costo_camino": costo, 
            "nodos_visitados": len(ruta)
        })
        
    if "greedy" in algoritmos:
        ruta, costo, t, mem = measure_performance(greedy, grafo, heuristica, inicio, objetivo)
        resultados.append({
            "algoritmo": "Greedy (Voraz)", 
            "ruta": ruta, 
            "tiempo_ms": round(t, 4), 
            "memoria_kb": round(mem, 4), 
            "costo_camino": costo, 
            "nodos_visitados": len(ruta)
        })
        
    if "a_star" in algoritmos:
        ruta, costo, t, mem = measure_performance(a_star, grafo, heuristica, inicio, objetivo)
        resultados.append({
            "algoritmo": "A* (Estrella)", 
            "ruta": ruta, 
            "tiempo_ms": round(t, 4), 
            "memoria_kb": round(mem, 4), 
            "costo_camino": costo, 
            "nodos_visitados": len(ruta)
        })
        
    return {"resultados": resultados}