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
 
## 📁 Archivos
 
| Archivo | Descripción |
|---|---|
| `escenario_base.py` | Benchmark con N=5 clientes — compara ambos algoritmos |
| `escenario_expandido_pruebaEstres.py` | Prueba de estrés con N=9 clientes — demuestra colapso de FB |
| `catering_gourmet_RutaUltimaMilla.ipynb` | Análisis empírico con gráficos y mapa interactivo de Lima |
 
 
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
 
## 🚀 Cómo ejecutar
 
```bash
# Escenario base
python escenario_base.py
 
# Prueba de estrés
python escenario_expandido_pruebaEstres.py
```
 
El notebook `.ipynb` se abre directamente en [Google Colab](https://colab.research.google.com/).  
 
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
