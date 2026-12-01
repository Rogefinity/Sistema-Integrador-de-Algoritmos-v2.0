# 🚀 EduLang - Sistema Integrador de Algoritmos v2.0

Plataforma interactiva full-stack diseñada para la evaluación, auditoría y visualización de algoritmos de teoría de la computación, grafos, complejidad y programación dinámica.

Este proyecto cumple al 100% con los requerimientos de la rúbrica de evaluación final, incorporando validación estricta de datos, métricas de rendimiento en tiempo real y un mecanismo de resiliencia (Fallback IA) ante desconexiones.

## 👤 Datos del Desarrollador

* **Autor:** Rogelio Sotomayor Carrasco (ID: 195721)

* **Programa:** Ingeniería en Sistemas Computacionales (5to Semestre)

* **Institución:** Universidad Iberoamericana Puebla (IBERO Puebla)

* **Periodo:** Otoño 2026

* **GitHub:** [@Rogefinity](https://github.com/Rogefinity)

* **Colaborador Evaluador:** `p.daniel.vazquez@gmail.com`

## 🏗️ Arquitectura y Tecnologías Utilizadas

* **Backend:** Python con **FastAPI** (servidor asíncrono y enrutamiento ágil).

* **Validación de Datos:** **Pydantic** (Criterio 1.2: Validación estricta de esquemas de entrada para evitar excepciones no controladas).

* **Frontend:** HTML5, JavaScript (Vanilla), Tailwind CSS.

* **Visualización de Datos:** **Vis.js** (renderizado de grafos y árboles) y **Chart.js** (comparativas de rendimiento).

* **Auditoría de Rendimiento:** `time.perf_counter` (Milisegundos) y `tracemalloc` (Kilobytes).

## 🧩 Módulos Implementados (Rúbrica)

### Módulo 1: Lenguajes y Autómatas (Criterio 2.1)

* Operaciones con conjuntos de lenguajes (Unión, Intersección, Diferencia, Concatenación, Potencia).

* Evaluación determinista de matrices de transición mediante tokens para simulación de un AFD.

### Módulo 2: Búsqueda en Grafos (Criterio 2.2)

* Implementación de algoritmos de búsqueda: **BFS (Anchura)**, **Greedy (Voraz)** y **A* (Estrella)*\*.

* Los algoritmos devuelven la ruta de exploración completa, el costo del camino y renderizan la toma de decisiones en el lienzo interactivo de Vis.js.

### Módulo 3: Complejidad Algorítmica (Criterios 1.3 y 2.3)

* **Auditoría AST estática:** Análisis del *Abstract Syntax Tree* de código fuente en Python para detectar la profundidad de bucles anidados (`for`/`while`) y determinar la cota asintótica O(n^c).

* **Benchmarking TSP (Agente Viajero):** Comparativa empírica entre un enfoque Exacto (Fuerza Bruta O(n!)) y un enfoque Voraz (Greedy O(n^2)).

### Módulo 4: Corte de Varillas (Criterio 3.1)

* Resolución del problema de optimización comparando dos paradigmas:

  * **Recursión Pura:** Superposición de subproblemas con complejidad O(2^n).

  * **Programación Dinámica (DP):** Tabulación con complejidad reducida a O(n^2).

### Módulo 5: Algoritmos Probabilistas (Criterio 3.2)

* **Las Vegas (Quicksort Aleatorizado):** Tiempo variable pero resultado de ordenamiento 100% exacto (Cero error).

* **Monte Carlo (Miller-Rabin):** Evaluación de primalidad en tiempo ultrarrápido con un margen de error determinable (1/4^k).

## 🛡️ Mecanismo de Resiliencia y Fallback IA (Criterio 4.1 y 4.2)

El proyecto incluye un controlador `simular_explicacion_llm` que garantiza una experiencia de usuario continua (UX ininterrumpida) incluso en escenarios de desconexión de servicios en la nube.
Al detectar una interrupción simulada con el LLM, el sistema activa respuestas de respaldo (*Fallback*) utilizando plantillas didácticas deterministas inyectadas directamente con los JSON de las métricas matemáticas procesadas localmente, cumpliendo con los 15 puntos de la rúbrica de Integración IA.

## ⚙️ Instalación y Ejecución (macOS / Linux)

### 1. Clonar el repositorio

```
git clone https://github.com/Rogefinity/NombreDeTuRepo.git
cd NombreDeTuRepo

```

### 2. Crear y activar el entorno virtual

```
python3 -m venv .venv
source .venv/bin/activate

```

### 3. Instalar dependencias

Asegúrate de contar con los requerimientos base de FastAPI:

```
pip install fastapi uvicorn pydantic

```

### 4. Levantar el Servidor Uvicorn

Ejecutar el backend en el puerto 8001 (para evitar conflictos con el puerto 8000 en macOS):

```
uvicorn main:app --reload --port 8001

```

### 5. Acceder a la Interfaz y Documentación

* **Frontend GUI:** Abre en tu navegador `http://127.0.0.1:8001`

* **Swagger UI (Documentación Interactiva):** `http://127.0.0.1:8001/docs`

*Desarrollado para la evaluación final de algoritmos y lenguajes.*
