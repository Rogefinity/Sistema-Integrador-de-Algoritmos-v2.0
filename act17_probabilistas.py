import time
import tracemalloc
import random

def quicksort_aleatorizado(arr):
    if len(arr) <= 1: return arr
    pivot = random.choice(arr)
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort_aleatorizado(left) + middle + quicksort_aleatorizado(right)

def miller_rabin(n, k):
    if n == 2 or n == 3: return True
    if n <= 1 or n % 2 == 0: return False
    
    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2
        
    for _ in range(k):
        a = random.randint(2, n - 2)
        x = pow(a, d, n)
        if x == 1 or x == n - 1: continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1: break
        else:
            return False
    return True

def benchmark_probabilistas(n_elementos=1000, n_primo=104729, k_rondas=5):
    arr_test = [random.randint(1, 10000) for _ in range(n_elementos)]
    
    tracemalloc.start()
    t0 = time.perf_counter()
    quicksort_aleatorizado(arr_test)
    t1 = time.perf_counter()
    _, peak_lv = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    tracemalloc.start()
    t0_mc = time.perf_counter()
    is_prime = miller_rabin(n_primo, k_rondas)
    t1_mc = time.perf_counter()
    _, peak_mc = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    return {
        "Las_Vegas_Quicksort": {"n_elementos": n_elementos, "tiempo_ms": (t1 - t0) * 1000, "memoria_kb": peak_lv / 1024, "certeza": "100% (Cero Error)"},
        "Monte_Carlo_MillerRabin": {"numero_evaluado": n_primo, "es_primo": is_prime, "k_rondas": k_rondas, "tiempo_ms": (t1_mc - t0_mc) * 1000, "memoria_kb": peak_mc / 1024, "certeza": f"Margen error 1/4^{k_rondas}"}
    }
