import time
import tracemalloc

def corte_varilla_recursivo(precios, n):
    if n <= 0: return 0, []
    max_val, mejores_cortes = float('-inf'), []
    for i in range(1, n + 1):
        if i - 1 < len(precios):
            val_resto, cortes_resto = corte_varilla_recursivo(precios, n - i)
            if precios[i-1] + val_resto > max_val:
                max_val = precios[i-1] + val_resto
                mejores_cortes = [i] + cortes_resto
    return max_val, mejores_cortes

def corte_varilla_dp(precios, n):
    dp, cortes = [0] * (n + 1), [0] * (n + 1)
    for i in range(1, n + 1):
        max_val = float('-inf')
        for j in range(1, i + 1):
            if j - 1 < len(precios):
                if max_val < precios[j-1] + dp[i-j]:
                    max_val = precios[j-1] + dp[i-j]
                    cortes[i] = j
        dp[i] = max_val
        
    res_cortes, temp = [], n
    while temp > 0:
        res_cortes.append(cortes[temp])
        temp -= cortes[temp]
    return dp[n], res_cortes
    
def auditar_corte_varillas(precios, longitud):
    tracemalloc.start()
    t0 = time.perf_counter()
    val_rec, cortes_rec = corte_varilla_recursivo(precios, longitud)
    t1 = time.perf_counter()
    _, peak_rec = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    tracemalloc.start()
    t0_dp = time.perf_counter()
    val_dp, cortes_dp = corte_varilla_dp(precios, longitud)
    t1_dp = time.perf_counter()
    _, peak_dp = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    return {
        "recursivo": {"ganancia": val_rec, "cortes": cortes_rec, "tiempo_ms": (t1 - t0) * 1000, "memoria_kb": peak_rec / 1024, "complejidad": "O(2^n)"},
        "dinamico": {"ganancia": val_dp, "cortes": cortes_dp, "tiempo_ms": (t1_dp - t0_dp) * 1000, "memoria_kb": peak_dp / 1024, "complejidad": "O(n^2)"}
    }
