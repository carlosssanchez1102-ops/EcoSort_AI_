MODELO DE CLASIFICACIÓN TF.JS

1. Abrir https://teachablemachine.withgoogle.com/ y crear un proyecto de imagen.
2. Crear las clases papel, plastico y carton.
3. Entrenar con al menos 15 fotos diferentes por clase.
4. Reservar otras 5 fotos por clase para prueba (no usarlas durante el entrenamiento).
5. Exportar el modelo en TensorFlow.js.
6. Copiar model.json, metadata.json y el archivo/pesos .bin exportados dentro de Tarea02/web/modelo/.
7. Ejecutar un servidor local desde Tarea02/web:
   python -m http.server 8000
8. Abrir http://localhost:8000

La carpeta modelo se entrega vacía intencionalmente: el PDF exige fotografías propias y un modelo realmente entrenado. No se inventa una precisión ni se presenta un modelo no entrenado como evidencia.
