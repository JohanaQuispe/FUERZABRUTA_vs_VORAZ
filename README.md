# 🛵 FUERZABRUTA vs VORAZ — Optimización Logística de Última Milla
 
> Comparativa algorítmica **O(n!)** vs **O(n²)** aplicada al problema de ruteo de vehículos (VRP) con restricciones de capacidad y ventanas de tiempo.  
> Caso de estudio: distribución de catering gourmet en **Lima Metropolitana**.
 
---
 
## 📌 Descripción
 
Este proyecto implementa y compara dos enfoques algorítmicos para resolver el **Vehicle Routing Problem (VRP)**:
 
| Algoritmo | Complejidad | Enfoque |
|-----------|-------------|---------|
| Fuerza Bruta | O(n!) | Evalúa todas las permutaciones posibles. Garantiza la solución óptima. |
| Algoritmo Voraz | O(n²) | Selecciona el nodo más cercano viable en cada paso. Heurístico y eficiente. |
 
El escenario modela una **cocina central en Ate** que debe entregar pedidos a clientes corporativos en distritos de Lima (San Isidro, Miraflores, Surco, San Borja, La Molina, Lince, San Luis) respetando:
 
- ⚖️ Capacidad máxima de carga por moto: **20 kg**
- 🕐 Ventana de tiempo de entrega: **13:00 – 15:00 hrs**
- 🛣️ Peajes en rutas específicas: **S/. 7.50**
- 🚦 Factor de congestión en hora punta: **×1.60**
---
 
## 📁 Estructura del Repositorio
 
```
FUERZABRUTA_vs_VORAZ/
│
├── escenario_base.py                       # Escenario con 5 clientes (N=5, 120 permutaciones)
├── escenario_expandido_pruebaEstres.py     # Prueba de estrés con 9 clientes (N=9, 362,880 permutaciones)
└── catering_gourmet_RutaUltimaMilla.ipynb  # Análisis interactivo y visualización comparativa
```
 
---
 
## 🧪 Escenarios
 
### Escenario Base — 5 clientes
- Nodos: Cocina Central (Ate) + 5 distritos
- Demanda total: 20 kg (igual al límite de capacidad)
- Permutaciones Fuerza Bruta: **5! = 120**
### Escenario Expandido — 9 clientes (Prueba de Estrés)
- Nodos: Cocina Central (Ate) + 9 distritos
- Incluye sub-sectores de Miraflores (Financiero, Larcomar)
- Permutaciones Fuerza Bruta: **9! = 362,880**
- Demuestra el **colapso combinatorio** de la Fuerza Bruta
- El Voraz activa **múltiples unidades motorizadas** cuando la capacidad se supera
---
 
## 📊 Resultados Clave
 
| Métrica | Fuerza Bruta (N=5) | Voraz (N=5) |
|---------|--------------------|-------------|
| Rutas evaluadas | 120 | ~25 |
| Tiempo de ruta (h) | óptimo | +X% vs óptimo |
| CPU (ms) | ~0.30 ms | < 0.01 ms |
| Garantía de optimalidad | ✅ Sí | ❌ No (heurístico) |
 
> Con N=9, la Fuerza Bruta puede tardar varios segundos; el Voraz responde en < 1 ms.
 
---
 
## 🚀 Cómo ejecutar
 
### Requisitos
```bash
pip install itertools  # Incluido en Python estándar
```
 
### Escenario base
```bash
python escenario_base.py
```
 
### Prueba de estrés
```bash
python escenario_expandido_pruebaEstres.py
```
 
### Notebook interactivo
Abrir `catering_gourmet_RutaUltimaMilla.ipynb` en Jupyter o Google Colab.
 
---
 
## 🧠 Conceptos Aplicados
 
- **VRP (Vehicle Routing Problem)** con restricciones múltiples
- **Fuerza Bruta** — búsqueda exhaustiva del espacio de soluciones
- **Algoritmo Voraz (Greedy)** — heurística del vecino más cercano
- **Complejidad computacional** — análisis empírico O(n!) vs O(n²)
- **Multi-flota** — despacho de múltiples motos cuando la capacidad se agota
---

## 📄 Licencia
 
Este proyecto es de uso académico y educativo.
