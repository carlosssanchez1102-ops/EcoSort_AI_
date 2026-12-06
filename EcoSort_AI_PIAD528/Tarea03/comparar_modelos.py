"""Compara Keras y TFLite para tres áreas; requiere ambos modelos."""
from pathlib import Path
import numpy as np, tensorflow as tf
root=Path(__file__).resolve().parent
keras_path=root.parent/"Tarea01"/"peso_papel.keras"
lite_path=root/"peso_papel.tflite"
if not keras_path.exists() or not lite_path.exists():
    raise FileNotFoundError("Ejecuta primero el notebook y tarea03.py.")
keras=tf.keras.models.load_model(keras_path)
it=tf.lite.Interpreter(model_path=str(lite_path)); it.allocate_tensors()
ii=it.get_input_details()[0]; oi=it.get_output_details()[0]
for area in [250.,500.,800.]:
    pk=float(keras.predict(np.array([[area]],dtype=np.float32),verbose=0)[0][0])
    it.set_tensor(ii["index"],np.array([[area]],dtype=ii["dtype"]))
    it.invoke(); pt=float(it.get_tensor(oi["index"])[0][0])
    print(f"Área {area:.0f} cm² | Keras {pk:.5f} g | TFLite {pt:.5f} g | diferencia {abs(pk-pt):.7f} g")
