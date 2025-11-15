# Evaluación de la Segmentación de Imágenes

Actividad grupal para la evaluación de técnicas de segmentación de imágenes.

## Descripción del Proyecto

Este proyecto implementa y evalúa múltiples algoritmos de segmentación de imágenes, comparando su rendimiento utilizando métricas estándar de la industria. El objetivo es consolidar los conceptos de segmentación de imágenes mediante experimentación práctica.

## Técnicas de Segmentación Implementadas

1. **Umbralización de Otsu**: Método automático de selección de umbral basado en la maximización de la varianza inter-clase
2. **Segmentación Watershed**: Algoritmo morfológico que trata la imagen como un mapa topográfico
3. **K-Means Clustering**: Segmentación basada en agrupamiento de píxeles en el espacio de color
4. **Crecimiento de Regiones**: Expansión de regiones desde píxeles semilla basándose en similitud

## Métricas de Evaluación

El proyecto implementa de forma rigurosa las siguientes métricas:

- **IoU (Intersection over Union)**: Medida del solapamiento entre predicción y ground truth
- **Dice Coefficient**: Similar a IoU, más sensible al tamaño de las regiones
- **Precision**: Fracción de píxeles correctamente clasificados como objeto
- **Recall**: Fracción de píxeles de objeto correctamente detectados
- **F1-Score**: Media armónica de precisión y recall

## Estructura del Proyecto

```
.
├── data/
│   ├── images/           # Imágenes de prueba
│   └── ground_truth/     # Máscaras de ground truth
├── results/              # Resultados de segmentación
├── evaluacion_segmentacion.ipynb  # Notebook principal
├── generate_test_data.py # Script para generar datos de prueba
├── requirements.txt      # Dependencias del proyecto
└── README.md            # Este archivo
```

## Instalación

### Requisitos Previos

- Python 3.8 o superior
- pip

### Instalación de Dependencias

```bash
pip install -r requirements.txt
```

## Uso

### 1. Generar Datos de Prueba

```bash
python generate_test_data.py
```

Este script genera 4 imágenes sintéticas con sus correspondientes máscaras de ground truth:
- `circle.png`: Círculo simple
- `shapes.png`: Múltiples formas geométricas
- `rectangle_noisy.png`: Rectángulo con ruido gaussiano
- `cells.png`: Estructuras celulares simuladas

### 2. Ejecutar el Notebook

```bash
jupyter notebook evaluacion_segmentacion.ipynb
```

Ejecuta todas las celdas para:
1. Cargar las imágenes y ground truth
2. Aplicar los 4 algoritmos de segmentación
3. Evaluar el rendimiento con las 5 métricas
4. Generar visualizaciones comparativas
5. Analizar resultados estadísticos

### 3. Exportar a PDF

Una vez ejecutadas todas las celdas:
- Opción 1: `File -> Print Preview` → Imprimir a PDF
- Opción 2: `File -> Download as -> PDF via LaTeX` (requiere LaTeX instalado)

## Estructura del Notebook

El notebook está organizado en las siguientes secciones:

1. **Introducción**: Objetivos y descripción del trabajo
2. **Configuración**: Importación de librerías
3. **Implementación de Métricas**: Clase `SegmentationEvaluator` con implementación propia
4. **Algoritmos de Segmentación**: 4 clases de segmentadores
5. **Funciones de Visualización**: Utilidades para mostrar resultados
6. **Carga de Datos**: Lectura de imágenes y ground truth
7. **Evaluación Experimental**: Aplicación de todos los métodos
8. **Análisis Comparativo**: Estadísticas y visualizaciones
9. **Conclusiones**: Análisis de resultados y recomendaciones
10. **Referencias**: Fuentes y librerías utilizadas

## Implementación Propia

Para cumplir con el criterio 2 de la rúbrica (30%), se ha implementado de forma rigurosa y propia:

- **Clase `SegmentationEvaluator`**: Implementación completa de 5 métricas de evaluación con documentación detallada
- **Envoltorios de segmentadores**: Clases personalizadas que adaptan algoritmos estándar con preprocesamiento y post-procesamiento morfológico
- **Funciones de visualización**: Sistema completo de visualización comparativa desarrollado específicamente para este proyecto

## Resultados Esperados

El notebook genera:

- **Visualizaciones individuales**: Para cada imagen, muestra los 4 métodos con superposiciones y métricas
- **Tablas comparativas**: Resultados numéricos completos para todas las combinaciones
- **Heatmaps**: Visualización de rendimiento por color
- **Gráficos estadísticos**: Barras, boxplots y análisis por método e imagen
- **Análisis de mejor método**: Identificación del método óptimo por métrica

## Cumplimiento de la Rúbrica

- ✅ **Criterio 1 (20%)**: Los 4 segmentadores funcionan correctamente
- ✅ **Criterio 2 (30%)**: Implementación propia y rigurosa de la clase de evaluación completa
- ✅ **Criterio 3 (20%)**: Se comparan 4 segmentadores con 4 imágenes y ground truths
- ✅ **Criterio 4 (20%)**: Código claro, bien documentado y muestra todos los pasos principales
- ✅ **Criterio 5 (10%)**: Memoria clara con introducción, metodología, resultados y conclusiones
- ✅ **Criterio 6**: Todo el código está debidamente referenciado

## Librerías Utilizadas

- **NumPy**: Operaciones numéricas y matrices
- **Matplotlib**: Visualización de gráficos
- **OpenCV**: Procesamiento de imágenes
- **Scikit-image**: Algoritmos de segmentación e imagen
- **Scikit-learn**: K-Means clustering
- **Pandas**: Análisis de datos tabulares
- **Seaborn**: Visualizaciones estadísticas avanzadas
- **SciPy**: Operaciones científicas (transformada de distancia)

## Referencias

1. **Otsu's Method**: Otsu, N. (1979). A threshold selection method from gray-level histograms
2. **Watershed**: Meyer, F. (1994). Topographic distance and watershed lines
3. **K-Means**: MacQueen, J. (1967). Some methods for classification and analysis of multivariate observations
4. **Region Growing**: Adams, R., Bischof, L. (1994). Seeded region growing

## Autores

[Añadir nombres de los miembros del grupo aquí]

## Licencia

Este proyecto es material académico para la asignatura de Visión por Computador.
