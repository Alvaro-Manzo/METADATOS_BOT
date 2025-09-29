# 🤖 METADATOS_BOT

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)
![Version](https://img.shields.io/badge/Version-2.0.0_Pro-gold?style=for-the-badge)

**🚀 Sistema Multi-Interfaz Profesional de Extracción de Metadatos**

*La herramienta más completa y fácil de usar para analizar archivos multimedia y documentos*

---

**👨‍💻 Desarrollado por:** [Alvaro-Manzo](https://github.com/Alvaro-Manzo)  
**📄 Licencia:** MIT  
**🔧 Versión:** 2.0.0 Pro  
**🆕 ¡NUEVO!** 4 interfaces diferentes para todos los usuarios

</div>

## 📖 ¿Qué es METADATOS_BOT?

METADATOS_BOT **v2.0.0 Pro** es la herramienta de análisis de metadatos más avanzada y fácil de usar disponible. Con **4 interfaces diferentes**, se adapta perfectamente a tu nivel de experiencia y preferencias de uso.

### 🎯 ¿Para qué sirve?

- **📸 Análisis forense digital** - Investigar metadatos de imágenes y documentos
- **🔍 Auditoría de archivos** - Verificar información de creación y modificación  
- **🌍 Geolocalización** - Extraer coordenadas GPS de fotos con enlaces directos a mapas
- **📊 Inventario digital** - Catalogar colecciones masivas de archivos multimedia
- **🛡️ Análisis de privacidad** - Verificar qué información exponen tus archivos
- **🤖 Procesamiento en lote** - Analizar cientos de archivos automáticamente
- **📈 Generación de reportes** - Crear informes profesionales consolidados

### 🆕 ¿Qué hay de nuevo en v2.0.0 Pro?

✨ **4 INTERFACES DIFERENTES** para todos los usuarios:
- 🎮 **Menú Interactivo** - Súper fácil, paso a paso
- 🖱️ **Drag & Drop** - Arrastra archivos y listo  
- 🖥️ **Interfaz Gráfica** - Ventanas y botones familiares
- 💻 **CLI Avanzado** - Para expertos y automatización

✨ **CARACTERÍSTICAS PROFESIONALES:**
- 📊 Procesamiento en lote inteligente
- 📈 Estadísticas y reportes avanzados
- 💾 Auto-guardado configurable
- 🎯 Selector de archivos integrado
- 🔍 Búsqueda por patrones y tipos
- ⚙️ Sistema de configuración persistente

## 📁 Archivos Soportados

<table>
<tr>
<td align="center">
<strong>🖼️ IMÁGENES</strong><br/>
<code>JPEG, PNG, TIFF, HEIC</code><br/>
<em>Metadatos EXIF, GPS, cámara</em>
</td>
<td align="center">
<strong>🎵 AUDIO</strong><br/>
<code>MP3, WAV, FLAC</code><br/>
<em>Tags ID3, duración, calidad</em>
</td>
</tr>
<tr>
<td align="center">
<strong>🎥 VIDEO</strong><br/>
<code>MP4, MOV, AVI</code><br/>
<em>Codec, duración, bitrate</em>
</td>
<td align="center">
<strong>📄 DOCUMENTOS</strong><br/>
<code>PDF, DOCX, XLSX, PPTX</code><br/>
<em>Autor, fechas, propiedades</em>
</td>
</tr>
</table>

## 🚀 Instalación Súper Fácil

### Método 1: Instalación Automática (Recomendado para principiantes)

```bash
# 1️⃣ Clona el repositorio
git clone https://github.com/Alvaro-Manzo/METADATOS_BOT.git
cd METADATOS_BOT

# 2️⃣ Instala automáticamente (Un solo comando)
python -m pip install -r requirements.txt

# 3️⃣ ¡Listo! Inicia el sistema multi-interfaz
python launcher.py
```

### Método 2: Con Entorno Virtual (Recomendado para expertos)

```bash
# 1️⃣ Crear entorno virtual
python -m venv .venv

# 2️⃣ Activar entorno (Windows)
.venv\Scripts\activate
# O en Mac/Linux:
source .venv/bin/activate

# 3️⃣ Instalar dependencias
pip install -r requirements.txt
```

### 🆘 ¿Problemas con la instalación?

<details>
<summary>🔧 Soluciones comunes (Click para expandir)</summary>

**❌ Error: "python no se reconoce"**
- Instala Python desde [python.org](https://python.org)
- Asegúrate de marcar "Add Python to PATH" durante la instalación

**❌ Error: "pip no encontrado"** 
```bash
python -m ensurepip --upgrade
```

**❌ Error de permisos en Mac/Linux**
```bash
python -m pip install --user -r requirements.txt
```

**❌ Problemas con bibliotecas C++** (Windows)
- Instala Visual Studio Build Tools o usa conda:
```bash
conda install pillow mutagen
```

</details>

## 🎮 Guía de Uso - Múltiples Formas de Usar

### � INICIO RÁPIDO - Elige tu interfaz favorita

```bash
# 🎯 Launcher principal (RECOMENDADO)
python launcher.py

# 🎮 Menú interactivo directo
python interactive_menu.py

# 🖱️ Drag & Drop directo
python drag_drop.py archivo1.jpg archivo2.pdf

# �️ Interfaz gráfica directo
python gui_interface.py

# 💻 CLI tradicional (para expertos)
python main.py --help
```

### 🟢 Para Principiantes - Menú Interactivo

El **menú interactivo** es perfecto si es tu primera vez:

1. Ejecuta `python launcher.py`
2. Elige opción **1** (Menú Interactivo)
3. Sigue las instrucciones paso a paso
4. ¡No necesitas memorizar comandos!

### 🟡 Para Usuarios Frecuentes - Drag & Drop

Perfecto para uso diario y análisis rápidos:

```bash
# �️ Arrastra archivos directamente
python drag_drop.py imagen1.jpg documento.pdf audio.mp3

# 📁 Analiza carpeta completa
python drag_drop.py
# Luego opción 2 (Analizar carpeta)

# 🔍 Buscar por tipo de archivo  
python drag_drop.py
# Luego opción 3 (Buscar por tipo)
```

### 🟠 Para Usuarios Visuales - Interfaz Gráfica

Interfaz familiar con ventanas y botones:

```bash
# 🖥️ Lanzar GUI
python gui_interface.py

# O desde el launcher principal
python launcher.py
# Luego opción 3 (Interfaz Gráfica)
```

**Características de la GUI:**
- 📂 Selector de archivos integrado
- 🖱️ Drag & drop dentro de la ventana
- 📊 Pestañas con diferentes vistas
- 💾 Guardado con diálogo visual
- 📋 Copia al portapapeles con un click

### 🔴 Para Expertos - CLI Avanzado

Máximo control y automatización:

```bash
# 🔧 Pipeline completo con filtrado
find . -name "*.jpg" -exec python main.py --file {} --format json \; | jq '.geo'

# 📈 Análisis masivo con timestamp  
python main.py --file imagen.jpg --verbose 2>&1 | tee "analysis_$(date +%Y%m%d_%H%M%S).log"

# 🛡️ Verificación de seguridad batch
python -c "
import os, subprocess
for f in os.listdir('.'):
    if f.endswith(('.jpg','.pdf')):
        subprocess.run(['python','main.py','--file',f,'--format','json'])
"

# 🚀 Procesamiento masivo con el sistema drag & drop
find /ruta/archivos -type f \( -name "*.jpg" -o -name "*.pdf" \) | xargs python drag_drop.py
```

## 🎛️ Opciones de Comando Explicadas

<table>
<tr><th>Opción</th><th>Descripción</th><th>Ejemplo</th></tr>
<tr>
<td><code>--file &lt;ruta&gt;</code></td>
<td>📁 Procesar archivo en tu computadora</td>
<td><code>--file "C:\fotos\vacaciones.jpg"</code></td>
</tr>
<tr>
<td><code>--url &lt;enlace&gt;</code></td>
<td>🌐 Descargar archivo de internet</td>
<td><code>--url "https://sitio.com/imagen.jpg"</code></td>
</tr>
<tr>
<td><code>--allow-download</code></td>
<td>✅ Dar permiso para descargar de URLs</td>
<td><code>--allow-download</code></td>
</tr>
<tr>
<td><code>--format json</code></td>
<td>📄 Salida en formato JSON (por defecto)</td>
<td><code>--format json</code></td>
</tr>
<tr>
<td><code>--format csv</code></td>
<td>📊 Salida para Excel/Sheets</td>
<td><code>--format csv</code></td>
</tr>
<tr>
<td><code>--format table</code></td>
<td>📋 Tabla bonita para leer</td>
<td><code>--format table</code></td>
</tr>
<tr>
<td><code>--verbose</code></td>
<td>🔍 Modo detallado (ver todo el proceso)</td>
<td><code>--verbose</code></td>
</tr>
</table>

### 💡 Combinaciones Útiles

```bash
# 🏆 Comando más completo (recomendado)
python main.py --file archivo.jpg --format table --verbose

# 💾 Guardar en archivo
python main.py --file imagen.jpg --format json > metadatos.json

# 🌐 Descargar y analizar
python main.py --url "https://ejemplo.com/foto.jpg" --allow-download --format table
```

## 📊 Ejemplos de Salida Real

### 🖼️ Metadatos de una Foto (JSON)

```json
{
  "file": "IMG_1234.JPG",
  "type": "image/jpeg", 
  "metadata": {
    "created_at": "2023-07-01T18:34:12Z",
    "camera_make": "Canon",
    "camera_model": "EOS 80D", 
    "exposure_time": "1/250",
    "f_number": 2.8,
    "iso": 200,
    "width": 6000,
    "height": 4000,
    "orientation": 1
  },
  "geo": {
    "lat": 19.432608,
    "lon": -99.133209,
    "maps_url": "https://maps.google.com/?q=19.432608,-99.133209"
  }
}
```

### 📋 Misma Foto en Formato Tabla

```
==================================================
Archivo: IMG_1234.JPG
Tipo: image/jpeg
==================================================

METADATOS:
------------------------------
created_at          : 2023-07-01T18:34:12Z
camera_make         : Canon
camera_model        : EOS 80D
exposure_time       : 1/250
f_number            : 2.8
iso                 : 200
width               : 6000
height              : 4000
orientation         : 1

INFORMACIÓN GEOGRÁFICA:
------------------------------
lat                 : 19.432608
lon                 : -99.133209
maps_url            : https://maps.google.com/?q=19.432608,-99.133209
```

### 🎵 Ejemplo con Archivo MP3

```json
{
  "file": "cancion.mp3",
  "type": "audio/mpeg",
  "metadata": {
    "title": "Bohemian Rhapsody",
    "artist": "Queen", 
    "album": "A Night at the Opera",
    "year": "1975",
    "duration": 355.23,
    "bitrate": 320,
    "sample_rate": 44100,
    "channels": 2
  },
  "geo": {}
}
```

## 🔍 ¿Qué Información Puede Extraer?

<details>
<summary>🖼️ <strong>IMÁGENES (JPG, PNG, TIFF, HEIC)</strong> - Click para ver detalles</summary>

#### 📸 Información de la Cámara
- **Marca y modelo** de la cámara/teléfono
- **Configuración técnica**: ISO, apertura (f-number), velocidad de obturación
- **Resolución**: ancho y alto en píxeles
- **Orientación**: horizontal/vertical/rotada

#### 📅 Fechas y Tiempos  
- **Fecha de creación** de la foto
- **Fecha de modificación** del archivo
- **Fecha original** (cuando se tomó realmente la foto)

#### 🌍 Geolocalización (GPS)
- **Coordenadas exactas** (latitud y longitud)
- **Enlace automático** a Google Maps
- **Información de ubicación** (si está disponible)

</details>

<details>
<summary>🎵 <strong>ARCHIVOS DE AUDIO (MP3, WAV, FLAC)</strong></summary>

#### 🎼 Tags Musicales
- **Título, artista, álbum** 
- **Año de lanzamiento**
- **Género musical**
- **Número de pista**

#### 🔊 Información Técnica
- **Duración exacta** en segundos
- **Calidad de audio** (bitrate)
- **Frecuencia de muestreo** (sample rate)  
- **Canales** (mono/estéreo)

</details>

<details>
<summary>🎥 <strong>ARCHIVOS DE VIDEO (MP4, MOV, AVI)</strong></summary>

#### 📹 Propiedades del Video
- **Duración total** del video
- **Calidad** (bitrate)
- **Codec utilizado**
- **Resolución** (si está disponible)

#### 📝 Metadatos del Archivo
- **Título y descripción**
- **Fechas** de creación y modificación
- **Información del software** de creación

</details>

<details>
<summary>📄 <strong>DOCUMENTOS PDF</strong></summary>

#### 👤 Información del Autor
- **Autor original** del documento
- **Título y asunto** del PDF
- **Creador** (software usado)
- **Productor** (convertidor PDF)

#### 📊 Propiedades del Documento
- **Número total de páginas**
- **Fecha de creación** del PDF
- **Última fecha de modificación**
- **Configuración de seguridad** (si hay)

</details>

<details>
<summary>📊 <strong>DOCUMENTOS OFFICE (DOCX, XLSX, PPTX)</strong></summary>

#### 💼 Información Corporativa
- **Autor y compañía**
- **Título del documento** 
- **Asunto y comentarios**
- **Categoría** del documento

#### ⏰ Historial del Archivo
- **Fecha de creación** original
- **Última modificación**
- **Tiempo total de edición**
- **Número de revisiones**

</details>

## 🏗️ Arquitectura Técnica

### 🔧 Bibliotecas Utilizadas

<table>
<tr><th>Tipo de Archivo</th><th>Biblioteca Principal</th><th>Biblioteca Backup</th><th>Propósito</th></tr>
<tr>
<td>🖼️ Imágenes</td>
<td><strong>Pillow</strong></td>
<td>exifread</td>
<td>EXIF, GPS, propiedades</td>
</tr>
<tr>
<td>🎵 Audio</td>
<td><strong>mutagen</strong></td>
<td>-</td>
<td>Tags ID3, duración, calidad</td>
</tr>
<tr>
<td>🎥 Video</td>
<td><strong>mutagen</strong></td>
<td>-</td>
<td>Metadatos de contenedor</td>
</tr>
<tr>
<td>📄 PDF</td>
<td><strong>PyPDF2</strong></td>
<td>-</td>
<td>Propiedades y metadatos</td>
</tr>
<tr>
<td>📊 Office</td>
<td><strong>python-docx</strong><br/><strong>openpyxl</strong></td>
<td>-</td>
<td>Propiedades corporativas</td>
</tr>
</table>

### 🛡️ Sistema de Respaldo (Fallback)

- **Inteligencia automática**: Si una biblioteca falla, usa automáticamente la alternativa
- **Manejo robusto de errores**: Nunca se rompe, siempre intenta extraer algo útil
- **Compatibilidad máxima**: Funciona incluso con instalaciones incompletas

## ⚡ Características Profesionales

### 🚀 Rendimiento y Eficiencia
- **🏃‍♂️ Súper rápido**: Procesa archivos grandes en segundos
- **💾 Memoria optimizada**: No carga archivos completos innecesariamente  
- **🔄 Procesamiento inteligente**: Solo extrae lo que necesitas

### 🛡️ Seguridad y Robustez
- **🔒 100% seguro**: Solo lee archivos, nunca los modifica
- **⚠️ Manejo de errores**: Funciona incluso con archivos corruptos
- **🔍 Validación automática**: Verifica tipos de archivo antes de procesar

### 📊 Formatos de Salida Profesionales  
- **📄 JSON**: Perfecto para APIs y programación
- **📊 CSV**: Importa directamente a Excel/Google Sheets
- **📋 Tabla**: Lectura humana super clara

### 🎯 Estándares de la Industria
- **📅 Fechas ISO8601**: Formato internacional estándar
- **🌍 Coordenadas decimales**: Compatible con todos los mapas
- **🔗 Enlaces automáticos**: Links directos a Google Maps

## 🚨 Casos de Uso Reales

<table>
<tr><th>👥 Usuario</th><th>🎯 Caso de Uso</th><th>💡 Beneficio</th></tr>
<tr>
<td>🔍 <strong>Investigador Digital</strong></td>
<td>Análisis forense de imágenes y documentos</td>
<td>Obtener evidencia y trazabilidad</td>
</tr>
<tr>
<td>📸 <strong>Fotógrafo Profesional</strong></td>
<td>Catalogar y organizar miles de fotos</td>
<td>Gestión automática de colecciones</td>
</tr>
<tr>
<td>🏢 <strong>Departamento de IT</strong></td>
<td>Auditoría de archivos corporativos</td>
<td>Cumplimiento y seguridad de datos</td>
</tr>
<tr>
<td>👤 <strong>Usuario Doméstico</strong></td>
<td>Verificar privacidad de fotos antes de compartir</td>
<td>Protección de información personal</td>
</tr>
<tr>
<td>🎓 <strong>Estudiante/Investigador</strong></td>
<td>Análisis académico de documentos</td>
<td>Obtener datos para investigación</td>
</tr>
</table>

## 🆘 Soporte y Ayuda

### 💬 ¿Necesitas Ayuda?

1. **📖 Lee esta documentación** completa
2. **🐛 ¿Encontraste un bug?** Abre un [Issue en GitHub](https://github.com/Alvaro-Manzo/METADATOS_BOT/issues)  
3. **💡 ¿Tienes una idea?** Comparte tu [sugerencia](https://github.com/Alvaro-Manzo/METADATOS_BOT/discussions)
4. **🤝 ¿Quieres contribuir?** Lee nuestro [código de conducta](https://github.com/Alvaro-Manzo/METADATOS_BOT/blob/main/CONTRIBUTING.md)

### 🔧 Solución de Problemas Comunes

<details>
<summary><strong>❌ "ModuleNotFoundError"</strong></summary>

```bash
# Reinstala las dependencias
pip install --force-reinstall -r requirements.txt

# O usa conda si tienes problemas con pip
conda install pillow mutagen
```
</details>

<details>
<summary><strong>❌ "Permission denied"</strong></summary>

```bash
# En Windows: Ejecuta como administrador
# En Mac/Linux: 
sudo python main.py --file archivo.jpg
# O cambia permisos:
chmod +x main.py
```
</details>

<details>
<summary><strong>❌ "No metadata found"</strong></summary>

- El archivo puede no tener metadatos
- Verifica que el archivo no esté corrupto  
- Usa `--verbose` para ver más detalles
</details>

## ⚖️ ÉTICA Y RESPONSABILIDAD LEGAL

<div align="center">
<strong>🛡️ USO RESPONSABLE SOLAMENTE</strong>
</div>

Esta herramienta está destinada **exclusivamente** para usos legales y éticos:

✅ **USOS PERMITIDOS:**
- 📁 Inventario de tus propios archivos
- 🔍 Análisis forense de tu equipo  
- 🤝 Análisis con consentimiento explícito por escrito
- 🏢 Auditorías corporativas autorizadas
- 🎓 Investigación académica ética

❌ **USOS PROHIBIDOS:**
- 🚫 Invasión de privacidad
- 🚫 Acceso no autorizado a sistemas
- 🚫 Análisis de archivos ajenos sin permiso
- 🚫 Cualquier uso malicioso o ilegal

> **⚠️ ADVERTENCIA LEGAL:** El autor (Alvaro Manzo) NO se hace responsable del uso indebido de esta herramienta. Es responsabilidad del usuario cumplir con todas las leyes locales e internacionales aplicables.

---

<div align="center">

## 📄 Licencia y Créditos

**📋 Licencia:** [MIT License](LICENSE) - Libre para uso comercial y personal  
**👨‍💻 Desarrollador:** [Alvaro-Manzo](https://github.com/Alvaro-Manzo)  
**⭐ ¿Te gustó?** ¡Dale una estrella al repositorio!  
**🤝 Contribuciones:** Siempre bienvenidas

[![GitHub stars](https://img.shields.io/github/stars/Alvaro-Manzo/METADATOS_BOT?style=social)](https://github.com/Alvaro-Manzo/METADATOS_BOT/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/Alvaro-Manzo/METADATOS_BOT?style=social)](https://github.com/Alvaro-Manzo/METADATOS_BOT/network)

---

**🔗 Links Útiles:**
[📥 Descargar](https://github.com/Alvaro-Manzo/METADATOS_BOT/archive/refs/heads/main.zip) | 
[🐛 Reportar Bug](https://github.com/Alvaro-Manzo/METADATOS_BOT/issues) | 
[💡 Sugerencias](https://github.com/Alvaro-Manzo/METADATOS_BOT/discussions) |
[📖 Documentación](https://github.com/Alvaro-Manzo/METADATOS_BOT/wiki)

</div>
