const MODEL_URL = "./modelo/model.json";
const METADATA_URL = "./modelo/metadata.json";
let model = null, imageElement = null;
const input = document.getElementById("imageInput");
const preview = document.getElementById("preview");
const button = document.getElementById("predictBtn");
const statusEl = document.getElementById("status");
input.addEventListener("change", e => {
  const file = e.target.files[0]; if (!file) return;
  const url = URL.createObjectURL(file); preview.src = url; preview.style.display = "block";
  preview.onload = () => { imageElement = preview; };
});
async function loadModel(){
  try {
    model = await tmImage.load(MODEL_URL, METADATA_URL);
    statusEl.textContent = "Modelo cargado correctamente. Ya puedes clasificar.";
    button.disabled = false;
  } catch(err) {
    statusEl.textContent = "No se encontró el modelo TF.js. Entrena en Teachable Machine y copia model.json, metadata.json y los pesos en la carpeta modelo/.";
    console.warn(err);
  }
}
button.addEventListener("click", async () => {
  if (!model || !imageElement) return;
  statusEl.textContent = "Analizando imagen…";
  const predictions = await model.predict(imageElement);
  predictions.sort((a,b) => b.probability-a.probability);
  const best = predictions[0], pct = best.probability*100;
  const result = document.getElementById("result");
  const confidence = document.getElementById("confidence");
  document.getElementById("meterFill").style.width = `${pct}%`;
  if (pct < 70) {
    result.textContent = "Resultado incierto";
  } else {
    result.textContent = `Residuo identificado: ${best.className}`;
  }
  confidence.textContent = `Confianza: ${pct.toFixed(1)} %`;
  statusEl.textContent = "Predicción finalizada.";
});
loadModel();
