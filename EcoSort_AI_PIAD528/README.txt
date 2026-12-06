ECOSORT AI — SENATI PIAD-528
Ingeniería de Software con Inteligencia Artificial — V semestre
Estudiante: Carlos Daniel Sánchez Vela

CONTENIDO
- Informe_EcoSort.pdf: informe técnico de las tres tareas.
- Tarea01/: CSV simulado de 40 filas, notebook de Colab y generador de datos.
- Tarea02/: aplicación web de clasificación y registro para 15 pruebas.
- Tarea03/: OpenCV, conversión TensorFlow Lite e inferencia local.
- Evidencias/: gráficos y esquema de arquitectura.

ORDEN RECOMENDADO
1) Tarea01: subir tarea01.ipynb a Google Colab y ejecutar todas las celdas.
   Descargar peso_papel.keras y colocarlo en Tarea01/.
2) Tarea02: entrenar en Teachable Machine con al menos 15 fotos por clase
   (papel, plastico, carton) y reservar 5 por clase. Exportar TensorFlow.js.
   Copiar model.json, metadata.json y pesos a Tarea02/web/modelo/.
   Desde Tarea02/web ejecutar: python -m http.server 8000
   Abrir: http://localhost:8000
3) Tarea03: instalar requirements.txt y ejecutar:
   python tarea03.py --imagen imagenes/papel_muestra.png --area 500
   Ejecutar comparar_modelos.py para comparar 250, 500 y 800 cm2.

INSTALACIÓN
python -m pip install -r requirements.txt

IMPORTANTE
Los datos del CSV son simulados. Las métricas del informe son una regresión
lineal de referencia, no la salida del modelo Keras. El notebook debe ejecutarse
para generar peso_papel.keras. El modelo TF.js requiere imágenes propias y
entrenamiento en Teachable Machine. No se inventaron resultados de clasificación
ni despliegue físico. Completar los datos de ID, instructor y centro si corresponde.
