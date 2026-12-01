import time
import tracemalloc

def evaluar_matriz_tokens(matriz, estado_inicial, estados_finales, palabra):
    tracemalloc.start()
    t0 = time.perf_counter()
    
    estado_actual = estado_inicial
    traza = [estado_actual]
    error = None
    
    for token in palabra:
        if estado_actual in matriz and token in matriz[estado_actual]:
            destinos = matriz[estado_actual][token]
            estado_actual = destinos[0] if isinstance(destinos, list) else destinos
            traza.append(estado_actual)
        else:
            error = f"No hay transición para el token '{token}' desde el estado {estado_actual}"
            break
            
    es_valida = estado_actual in estados_finales if not error else False
    
    t1 = time.perf_counter()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    return {
        "pertenece": es_valida,
        "estados_alcanzados": traza,
        "estados_aceptacion_alcanzados": [s for s in traza if s in estados_finales],
        "error": error,
        "tiempo_ms": (t1-t0)*1000,
        "memoria_kb": peak/1024
    }

