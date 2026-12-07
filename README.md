# Historia de las Matemáticas — Berkeley y los Infinitesimales (Vídeo en Manim)

Proyecto colaborativo de **Héctor**, **David** y **Álvaro** sobre el Tema 11 (*Berkeley y los infinitesimales*), usando [`3b1b/manim`](https://github.com/3b1b/manim) (`manimgl`).

## Estructura del repositorio

- `Tema_11_Berkeley_infinitesimales.pdf`: Enunciado y rúbrica de evaluación.
- `pdf_content.txt`: Texto extraído del PDF.
- `guion.md`: Guion completo (10–15 min) con reparto equilibrado entre **Héctor**, **David** y **Álvaro**, timestamps y marcas de escena.
- `video_berkeley.py`: Código en `manimgl` con las 10 escenas (`Scene01_Contexto` … `Scene10_BibliografiaCierre`).
- `custom_config.yml`: Configuración de `manimgl` (fuentes, resolución, carpeta de salida).
- `fuentes/`: Fuentes históricas primarias descargadas (Berkeley *The Analyst* 1734, Newton *De quadratura curvarum* 1704 y *Principia*, Jurin 1734, Robins 1735, Walton 1735).
- `fonts/`: Fuentes tipográficas usadas en el vídeo (`Lato` y `CMU Serif / Sans Serif`).
- `raster_images/`: Retratos y portadas históricas de dominio público usados en las escenas.
- `videos/Berkeley_Infinitesimales_Final.mp4`: Vídeo final renderizado (12:30, 1080p 30fps).

## Cómo configurar el entorno para editar y renderizar

### Requisitos del sistema
1. **Python 3.10 – 3.12** (probado con Python 3.11)
2. **FFmpeg** en el `PATH`
3. **LaTeX** (MiKTeX en Windows o TeX Live en Linux/macOS) + `dvisvgm`
4. **Fuentes**: Instala los archivos `.ttf`/`.otf` de la carpeta `fonts/` en tu sistema (en Windows: seleccionar y *Instalar*).

### Instalación en Windows (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
*(Si prefieres instalar `3b1b/manim` en modo editable desde GitHub: `git clone https://github.com/3b1b/manim.git manim; pip install -e ./manim`)*

### Renderizar escenas individuales o el vídeo completo
```powershell
# Previsualizar o renderizar una escena (720p rápido; usa -h para 1080p)
.\.venv\Scripts\manimgl.exe video_berkeley.py Scene01_Contexto -w -m

# Renderizar todas las escenas y concatenarlas con ffmpeg:
# (ver nombres de las 10 clases en video_berkeley.py)
```
