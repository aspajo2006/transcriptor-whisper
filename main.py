import whisper
import os
import time
import tkinter as tk
from tkinter import filedialog, messagebox

# === Crear ventana oculta para el diálogo de archivos ===
root = tk.Tk()
root.withdraw()

# === Seleccionar archivo de audio ===
audio_path = filedialog.askopenfilename(
    title="Selecciona tu archivo de audio",
    filetypes=[("Archivos de audio", "*.mp3 *.wav *.m4a *.ogg *.flac *.aac *.wma")]
)

# === Verificar si el usuario canceló ===
if not audio_path:
    messagebox.showinfo("Transcriptor", "No seleccionaste ningún archivo.")
    exit()

# === Cargar modelo Whisper ===
print("Cargando modelo Whisper (puede tardar un poco la primera vez)...")
model = whisper.load_model("base")  # Cambiar a "small", "medium", "large" si quieres más precisión

# === Iniciar cronómetro ===
inicio = time.time()
print(f" Transcribiendo audio: {os.path.basename(audio_path)}\n")

# === Transcribir audio ===
result = model.transcribe(audio_path)
texto = result["text"]
idioma = result.get("language", "desconocido")
tiempo_total = round(time.time() - inicio, 2)

# === Crear nombre y ruta del archivo .txt ===
nombre_base = os.path.splitext(os.path.basename(audio_path))[0]
nombre_txt = f"{nombre_base}_transcripcion.txt"
ruta_txt = os.path.join(os.path.dirname(audio_path), nombre_txt)

# === Guardar transcripción en .txt ===
with open(ruta_txt, "w", encoding="utf-8") as f:
    f.write(f"Idioma detectado: {idioma}\n")
    f.write(f"Tiempo de procesamiento: {tiempo_total} segundos\n\n")
    f.write("Transcripción completa:\n")
    f.write(texto)

# === Mostrar resultados ===
print("Idioma detectado:", idioma)
print(f" Tiempo total: {tiempo_total} segundos")
print("\Transcripción del audio:\n")
print(texto)

messagebox.showinfo(
    "Transcripción completada",
    f"El texto se guardó correctamente en:\n{ruta_txt}\n\nIdioma detectado: {idioma}\nTiempo de procesamiento: {tiempo_total} segundos"
)

