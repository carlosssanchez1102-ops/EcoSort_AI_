"""EcoSort AI - procesamiento OpenCV e inferencia TensorFlow Lite.
Ejecutar después de entrenar Tarea01 y guardar peso_papel.keras.
El área se ingresa manualmente; OpenCV NO la detecta automáticamente.
"""
from pathlib import Path
import argparse, cv2, numpy as np
import tensorflow as tf

ROOT = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("--imagen", default=str(ROOT/"imagenes"/"papel_muestra.png"))
parser.add_argument("--area", type=float, default=500.0, help="Área manual en cm2")
parser.add_argument("--keras", default=str(ROOT.parent/"Tarea01"/"peso_papel.keras"))
args = parser.parse_args()

img = cv2.imread(args.imagen)
if img is None:
    raise FileNotFoundError(f"No se pudo abrir la imagen: {args.imagen}")
resized = cv2.resize(img, (640, 480))
gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
cv2.imwrite(str(ROOT/"imagenes"/"papel_redimensionado.jpg"), resized)
cv2.imwrite(str(ROOT/"imagenes"/"papel_grises.jpg"), gray)

keras_path = Path(args.keras)
if not keras_path.exists():
    raise FileNotFoundError("Primero ejecuta Tarea01/tarea01.ipynb en Colab y coloca peso_papel.keras en Tarea01.")
model = tf.keras.models.load_model(keras_path)
converter = tf.lite.TFLiteConverter.from_keras_model(model)
tflite_model = converter.convert()
tflite_path = ROOT/"peso_papel.tflite"
tflite_path.write_bytes(tflite_model)
print(f"Tamaño Keras: {keras_path.stat().st_size} bytes")
print(f"Tamaño TFLite: {tflite_path.stat().st_size} bytes")

interpreter = tf.lite.Interpreter(model_path=str(tflite_path))
interpreter.allocate_tensors()
input_info = interpreter.get_input_details()[0]
output_info = interpreter.get_output_details()[0]
x = np.array([[args.area]], dtype=input_info["dtype"])
interpreter.set_tensor(input_info["index"], x)
interpreter.invoke()
peso = float(interpreter.get_tensor(output_info["index"])[0][0])
cv2.putText(resized, f"Area manual: {args.area:.1f} cm2", (20,35),
            cv2.FONT_HERSHEY_SIMPLEX, .8, (20,70,30), 2)
cv2.putText(resized, f"Peso estimado: {peso:.4f} g", (20,75),
            cv2.FONT_HERSHEY_SIMPLEX, .8, (20,70,30), 2)
out = ROOT/"imagenes"/"resultado_ecosort.jpg"
cv2.imwrite(str(out), resized)
print(f"Predicción TFLite: {peso:.4f} g; salida: {out}")
print("Entrada:", input_info["shape"], input_info["dtype"])
