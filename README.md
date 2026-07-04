# Transcriptor de Audio con Whisper

Aplicación de escritorio en Python que permite seleccionar un archivo de audio mediante una ventana gráfica, transcribirlo automáticamente usando el modelo **Whisper** de OpenAI, y guardar el resultado en un archivo `.txt`.

## Características

- Selección de archivo de audio mediante interfaz gráfica (Tkinter).
- Soporta formatos: `.mp3`, `.wav`, `.m4a`, `.ogg`, `.flac`, `.aac`, `.wma`.
- Detección automática del idioma del audio.
- Guarda la transcripción junto con el tiempo de procesamiento en un archivo `.txt`.
- Muestra un cuadro de diálogo con el resultado al finalizar.

## Requisitos previos

- Python 3.9 o superior.
- [FFmpeg](https://ffmpeg.org/download.html) instalado y disponible en el PATH (Whisper lo necesita para leer los archivos de audio).
  - Windows: `choco install ffmpeg` o descarga manual.
  - macOS: `brew install ffmpeg`
  - Linux: `sudo apt install ffmpeg`

## Instalación

1. Clona el repositorio:
   ```bash
   git clone https://github.com/TU-USUARIO/TU-REPOSITORIO.git
   cd TU-REPOSITORIO
   ```

2. Crea un entorno virtual (recomendado):
   ```bash
   python -m venv venv
   ```

3. Actívalo:
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

4. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Uso

Ejecuta el script:

```bash
python main.py
```

Se abrirá una ventana para seleccionar el archivo de audio. Al finalizar la transcripción, se guardará un archivo `NOMBRE_transcripcion.txt` en la misma carpeta del audio original.

## Notas

- El modelo usado por defecto es `"base"`. Puedes cambiarlo en `main.py` por `"small"`, `"medium"` o `"large"` para mayor precisión (a costa de más tiempo y RAM/VRAM).
- La primera ejecución descargará el modelo de Whisper, por lo que requiere conexión a internet.

## Licencia

Este proyecto se distribuye bajo la licencia MIT.
