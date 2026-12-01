from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from schemas import (
    LenguajeInput, AutomataMatrizInput, GrafoBusquedaInput, OrdenamientoInput,
    ComplejidadASTInput, TSPInput, VarillasInput, ProbabilistaInput
)

from modulos.act3_lenguajes import evaluar_lenguaje
from modulos.act6_automatas import evaluar_matriz_tokens
from modulos.act12_grafos import comparar_grafos_custom
from modulos.act13_ordenamiento import comparar_ordenamientos
from modulos.act11_complejidad import analizar_codigo_ast, tsp_exacto, tsp_voraz
from modulos.act4_varillas import auditar_corte_varillas
from modulos.act17_probabilistas import benchmark_probabilistas

app = FastAPI(title="EduLang - Sistema Integrador v2.0")
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def servir_interfaz():
    return FileResponse("static/index.html")

def simular_explicacion_llm(json_respuesta: dict, modulo: str) -> str:
    fallo_conexion = True
    if fallo_conexion:
        return f"[Fallback IA Activado]: Operación completada exitosamente en el módulo de {modulo}. Las métricas de tiempo y memoria fueron procesadas sin conexión externa."
    return "Respuesta LLM exitosa"

@app.post("/api/lenguajes/operar")
def lenguajes(d: LenguajeInput):
    res = evaluar_lenguaje(d.lenguaje_a, d.lenguaje_b, d.operacion, d.potencia)
    res["explicabilidad_ia"] = simular_explicacion_llm(res, "Lenguajes")
    return res

@app.post("/api/automata/evaluar-matriz")
def automata(d: AutomataMatrizInput):
    res = evaluar_matriz_tokens(d.transiciones, d.estado_inicial, d.estados_finales, d.palabra)
    res["explicabilidad_ia"] = simular_explicacion_llm(res, "Autómatas")
    return res

@app.post("/search/comparar-grafos")
def grafos(d: GrafoBusquedaInput):
    res = comparar_grafos_custom(d.grafo, {}, d.origen, d.destino, d.algoritmos)
    res["explicabilidad_ia"] = simular_explicacion_llm(res, "Grafos")
    return res

@app.post("/api/ordenamiento/comparar")
def ordenamiento(d: OrdenamientoInput):
    res = comparar_ordenamientos(d.datos, d.algoritmos)
    res["explicabilidad_ia"] = simular_explicacion_llm(res, "Ordenamiento")
    return res

@app.post("/api/modulo3/ast-bucles")
def ast_auditar(d: ComplejidadASTInput):
    return analizar_codigo_ast(d.codigo_python)

@app.post("/api/modulo3/tsp")
def tsp_benchmark(d: TSPInput):
    return {"Exacto_FuerzaBruta": tsp_exacto(d.matriz_distancias, d.nodo_origen), "Voraz_Greedy": tsp_voraz(d.matriz_distancias, d.nodo_origen)}

@app.post("/api/modulo4/corte-varillas")
def corte_varillas(d: VarillasInput):
    return auditar_corte_varillas(d.precios, d.longitud_varilla)

@app.post("/api/modulo5/probabilistas")
def probabilistas(d: ProbabilistaInput):
    return benchmark_probabilistas(d.n_elementos, d.n_primo, d.k_rondas)

