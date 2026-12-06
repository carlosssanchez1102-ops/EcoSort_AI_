# EcoSort AI ♻️

**Clasificación inteligente de residuos y estimación del peso de papel**  
Proyecto académico integrado del módulo **PIAD-528 – Taller de Desarrollo de Aplicaciones con Machine Learning**, V semestre.

## Descripción

EcoSort AI reúne tres tareas que forman parte de un mismo proyecto progresivo:

1. **Tarea 01 – Regresión con Keras:** prepara 40 registros simulados y entrena un modelo para estimar el peso del papel a partir de un área ingresada en cm².
2. **Tarea 02 – Clasificación web:** integra un modelo de Teachable Machine exportado a TensorFlow.js para clasificar imágenes en papel, plástico o cartón.
3. **Tarea 03 – Visión artificial e IA en el borde:** procesa imágenes con OpenCV y convierte el modelo de regresión a TensorFlow Lite para realizar inferencias localmente.

> **Importante:** las tres tareas son etapas de un solo proyecto. El peso se estima usando el área proporcionada; el programa no mide el peso real ni detecta automáticamente el área de la hoja.

## Estructura del repositorio

```text
EcoSort_AI_PIAD528/
├── README.md
├── README.txt
├── requirements.txt
├── Informe_EcoSort.pdf
├── Evidencias/
│   ├── arquitectura_ecosort.png
│   ├── real_vs_predicho_referencia.png
│   └── regresion_area_peso.png
├── Tarea01/
│   ├── tarea01.ipynb
│   ├── generar_datos.py
│   └── peso_papel.csv
├── Tarea02/
│   ├── README_MODELO.txt
│   ├── pruebas/
│   │   └── registro_15_pruebas.csv
│   └── web/
│       ├── index.html
│       ├── styles.css
│       ├── app.js
│       └── modelo/              # agregar aquí la exportación real de Teachable Machine
└── Tarea03/
    ├── tarea03.py
    ├── comparar_modelos.py
    └── imagenes/
        └── papel_muestra.png
```

## Requisitos

- Python 3.10 u otra versión compatible con las versiones instaladas de TensorFlow y OpenCV.
- Google Colab recomendado para ejecutar el notebook de la Tarea 01.
- Navegador web moderno.
- Teachable Machine para entrenar el clasificador de imágenes de la Tarea 02.

Instala las dependencias desde la carpeta raíz:

```bash
python -m venv .venv
```

En Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

En macOS/Linux:

```bash
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Cómo ejecutar el proyecto

### 1. Tarea 01 – Entrenar el modelo de peso

1. Abre `Tarea01/tarea01.ipynb` en Google Colab.
2. Ejecuta las celdas en orden.
3. Revisa las métricas MSE, RMSE y R², los gráficos y las tres estimaciones.
4. Descarga el archivo generado `peso_papel.keras` y guárdalo dentro de `Tarea01/`.

El conjunto de datos incluido es **simulado**: utiliza como referencia `peso (g) = área (cm²) × 0.008`, con una pequeña variación aleatoria. No representa mediciones de laboratorio.

### 2. Tarea 02 – Clasificar residuos en la web

1. En Teachable Machine crea un proyecto de imágenes con las clases `papel`, `plastico` y `carton`.
2. Usa al menos 15 imágenes de entrenamiento por clase y reserva 5 imágenes independientes por clase para las pruebas.
3. Entrena y exporta el modelo en formato TensorFlow.js.
4. Copia `model.json`, `metadata.json` y el archivo de pesos exportado dentro de `Tarea02/web/modelo/`.
5. Abre una terminal en `Tarea02/web/` y ejecuta:

```bash
python -m http.server 8000
```

6. Abre `http://localhost:8000` en el navegador, selecciona una imagen y pulsa **Clasificar residuo**.

La interfaz muestra **“Resultado incierto”** cuando la confianza es menor al 70 %. El navegador necesita conexión a internet para cargar TensorFlow.js desde CDN.

### 3. Tarea 03 – OpenCV y TensorFlow Lite

Primero asegúrate de haber generado `Tarea01/peso_papel.keras`. Desde la carpeta raíz ejecuta:

```bash
python Tarea03/tarea03.py --imagen Tarea03/imagenes/papel_muestra.png --area 500
```

El programa redimensiona la imagen, crea una versión en escala de grises, convierte el modelo Keras a TensorFlow Lite y realiza una estimación con el área indicada manualmente.

Para comparar Keras y TFLite en tres áreas:

```bash
python Tarea03/comparar_modelos.py
```

## Estado de los archivos de modelos y resultados

Este repositorio incluye el código base, el notebook, los datos simulados, la interfaz web, una imagen de muestra y documentación. Para completar la ejecución real todavía se deben generar o incorporar:

- `Tarea01/peso_papel.keras`, ejecutando el notebook.
- Los archivos `model.json`, `metadata.json` y pesos del clasificador TF.js, después de entrenarlo en Teachable Machine.
- `Tarea03/peso_papel.tflite`, que se genera al ejecutar el script de la Tarea 03.
- Las evidencias y resultados medidos durante las pruebas reales.

Los registros de prueba incluidos son una plantilla para completar; no deben presentarse como resultados reales sin ejecutar las pruebas. Las imágenes y gráficos identificados como referencia tampoco sustituyen capturas de una ejecución propia.

## Limitaciones

- La estimación de peso depende de datos simulados y de la fórmula de referencia para papel de 80 g/m².
- El área debe ingresarse manualmente.
- La precisión del clasificador depende de las imágenes utilizadas para entrenarlo y probarlo.
- El uso de TensorFlow Lite es una demostración de inferencia local; no implica que se haya desplegado físicamente en Arduino o Raspberry Pi.

## Tecnologías

Python · TensorFlow · Keras · Pandas · NumPy · Matplotlib · OpenCV · TensorFlow Lite · TensorFlow.js · HTML · CSS · JavaScript · Google Colab.

## Uso académico

Proyecto desarrollado como práctica académica. Los datos simulados, las limitaciones y los resultados pendientes se declaran para mantener la reproducibilidad y no confundir ejemplos con pruebas reales.
