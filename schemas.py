from pydantic import BaseModel, Field
from typing import List, Dict, Optional, Union, Any

class LenguajeInput(BaseModel):
    lenguaje_a: List[str]
    lenguaje_b: List[str]
    operacion: str
    potencia: int = 2

class AutomataMatrizInput(BaseModel):
    tipo: str
    palabra: str
    alfabeto: List[str]
    estados: List[str]
    estado_inicial: str
    estados_finales: List[str]
    transiciones: Dict[str, Dict[str, Any]]

class GrafoBusquedaInput(BaseModel):
    grafo: Dict[str, List[List[Union[str, int]]]]
    origen: str
    destino: str
    algoritmos: List[str]
    limite_nodos: float = 1.0

class OrdenamientoInput(BaseModel):
    datos: List[int]
    algoritmos: List[str]

# Nuevos
class ComplejidadASTInput(BaseModel):
    codigo_python: str

class TSPInput(BaseModel):
    matriz_distancias: List[List[int]]
    nodo_origen: int = 0

class VarillasInput(BaseModel):
    precios: List[int]
    longitud_varilla: int

class ProbabilistaInput(BaseModel):
    n_elementos: int = 1000
    n_primo: int = 104729
    k_rondas: int = 5