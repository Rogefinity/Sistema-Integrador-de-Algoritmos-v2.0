import ast
import time
import tracemalloc
import itertools

class LoopVisitor(ast.NodeVisitor):
    def __init__(self):
        self.max_depth = 0
        self.current_depth = 0

    def visit_For(self, node):
        self.current_depth += 1
        self.max_depth = max(self.max_depth, self.current_depth)
        self.generic_visit(node)
        self.current_depth -= 1

    def visit_While(self, node):
        self.current_depth += 1
        self.max_depth = max(self.max_depth, self.current_depth)
        self.generic_visit(node)
        self.current_depth -= 1

def analizar_codigo_ast(codigo_fuente):
    """Auditoría estática de bucles anidados usando Abstract Syntax Tree (Criterios 1.3 y 2.3)"""
    try:
        tree = ast.parse(codigo_fuente)
        visitor = LoopVisitor()
        visitor.visit(tree)
        depth = visitor.max_depth
        cota = f"O(n^{depth})" if depth > 0 else "O(1)"
        return {"profundidad_bucles": depth, "cota_asintotica": cota, "status": "ok"}
    except Exception as e:
        return {"status": "error", "mensaje": str(e)}

def tsp_exacto(matriz, inicio=0):
    n = len(matriz)
    nodos = list(range(n))
    nodos.remove(inicio)
    min_path, min_cost = [], float('inf')
    
    tracemalloc.start()
    t0 = time.perf_counter()
    
    for perm in itertools.permutations(nodos):
        costo_actual = 0
        k = inicio
        for j in perm:
            costo_actual += matriz[k][j]
            k = j
        costo_actual += matriz[k][inicio]
        if costo_actual < min_cost:
            min_cost = costo_actual
            min_path = [inicio] + list(perm) + [inicio]
            
    t1 = time.perf_counter()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    return {"ruta": min_path, "costo": min_cost, "tiempo_ms": (t1 - t0) * 1000, "memoria_kb": peak / 1024, "complejidad": "O(n!)"}

def tsp_voraz(matriz, inicio=0):
    n = len(matriz)
    nodos_no_visitados = list(range(n))
    nodos_no_visitados.remove(inicio)
    ruta, costo_total, nodo_actual = [inicio], 0, inicio
    
    tracemalloc.start()
    t0 = time.perf_counter()
    
    while nodos_no_visitados:
        nodo_siguiente = min(nodos_no_visitados, key=lambda x: matriz[nodo_actual][x])
        costo_total += matriz[nodo_actual][nodo_siguiente]
        ruta.append(nodo_siguiente)
        nodos_no_visitados.remove(nodo_siguiente)
        nodo_actual = nodo_siguiente
        
    costo_total += matriz[nodo_actual][inicio]
    ruta.append(inicio)
    
    t1 = time.perf_counter()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    return {"ruta": ruta, "costo": costo_total, "tiempo_ms": (t1 - t0) * 1000, "memoria_kb": peak / 1024, "complejidad": "O(n^2)"}
