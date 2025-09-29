#!/usr/bin/env python3
"""
🤖 METADATOS_BOT - Extractor Profesional de Metadatos
=======================================================

Herramienta avanzada para extraer metadatos de archivos multimedia y documentos.
Soporta imágenes, audio, video, PDFs y documentos Office con máxima precisión.

Autor: Alvaro Manzo (https://github.com/Alvaro-Manzo)
Repositorio: https://github.com/Alvaro-Manzo/METADATOS_BOT
Licencia: MIT
Versión: 1.0.0
"""

import argparse
import json
import csv
import io
import logging
import os
import sys
import tempfile
import urllib.request
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional, List
import mimetypes

# Imports de bibliotecas especializadas
try:
    from PIL import Image
    from PIL.ExifTags import TAGS, GPSTAGS
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

try:
    import exifread
    EXIFREAD_AVAILABLE = True
except ImportError:
    EXIFREAD_AVAILABLE = False

try:
    from mutagen import File as MutagenFile
    from mutagen.mp3 import MP3
    from mutagen.wave import WAVE
    from mutagen.mp4 import MP4
    MUTAGEN_AVAILABLE = True
except ImportError:
    MUTAGEN_AVAILABLE = False

try:
    import PyPDF2
    PYPDF2_AVAILABLE = True
except ImportError:
    PYPDF2_AVAILABLE = False

try:
    from docx import Document as DocxDocument
    DOCX_AVAILABLE = True
except ImportError:
    DOCX_AVAILABLE = False

try:
    from openpyxl import load_workbook
    OPENPYXL_AVAILABLE = True
except ImportError:
    OPENPYXL_AVAILABLE = False


class MetadataExtractor:
    """
    🔍 Extractor Principal de Metadatos
    
    Clase profesional que maneja la extracción inteligente de metadatos
    de múltiples tipos de archivos con sistema de fallback robusto.
    """
    
    def __init__(self, verbose: bool = False):
        self.verbose = verbose
        self.logger = self._setup_logging()
        self.version = "1.0.0"
        
        # Mostrar información de inicio si está en modo verbose
        if verbose:
            self._print_startup_info()
    
    def _setup_logging(self) -> logging.Logger:
        """🔧 Configura el sistema de logging profesional"""
        logger = logging.getLogger(__name__)
        
        # Limpiar handlers existentes
        for handler in logger.handlers[:]:
            logger.removeHandler(handler)
        
        handler = logging.StreamHandler()
        
        if self.verbose:
            formatter = logging.Formatter(
                '🔍 [%(asctime)s] %(levelname)s: %(message)s',
                datefmt='%H:%M:%S'
            )
            logger.setLevel(logging.DEBUG)
        else:
            formatter = logging.Formatter('⚠️  %(levelname)s: %(message)s')
            logger.setLevel(logging.WARNING)
        
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        return logger
    
    def _print_startup_info(self):
        """🚀 Muestra información de inicio del programa"""
        print(f"""
{'='*60}
🤖 METADATOS_BOT v{self.version} - Modo Profesional Activado
{'='*60}
📊 Estado de Bibliotecas:
   🖼️  Pillow (imágenes): {'✅ Disponible' if PIL_AVAILABLE else '❌ No encontrada'}
   📷 exifread (EXIF): {'✅ Disponible' if EXIFREAD_AVAILABLE else '❌ No encontrada'}  
   🎵 mutagen (audio/video): {'✅ Disponible' if MUTAGEN_AVAILABLE else '❌ No encontrada'}
   📄 PyPDF2 (PDF): {'✅ Disponible' if PYPDF2_AVAILABLE else '❌ No encontrada'}
   📊 python-docx (Word): {'✅ Disponible' if DOCX_AVAILABLE else '❌ No encontrada'}
   📈 openpyxl (Excel): {'✅ Disponible' if OPENPYXL_AVAILABLE else '❌ No encontrada'}

🔍 Iniciando análisis de archivos...
{'='*60}
        """)
    
    def _print_processing_stats(self, file_path: Path, metadata_count: int, geo_count: int):
        """📊 Muestra estadísticas de procesamiento"""
        if self.verbose:
            status_emoji = "✅" if metadata_count > 0 else "⚠️"
            geo_emoji = "🌍" if geo_count > 0 else "📍"
            
            print(f"""
📁 Archivo procesado: {file_path.name}
{status_emoji} Metadatos extraídos: {metadata_count} campos
{geo_emoji} Datos geográficos: {geo_count} campos
{'─'*40}
            """)
    
    def extract_metadata(self, file_path: str) -> Dict[str, Any]:
        """
        🔍 Extrae metadatos de un archivo con inteligencia automática
        
        Args:
            file_path: Ruta al archivo a procesar
            
        Returns:
            Dict con metadatos estructurados
            
        Raises:
            FileNotFoundError: Si el archivo no existe
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"❌ Archivo no encontrado: {file_path}")
        
        file_path = Path(file_path)
        
        # Verificar tamaño del archivo
        file_size = file_path.stat().st_size
        if file_size == 0:
            raise ValueError(f"❌ El archivo está vacío: {file_path}")
        
        mime_type, _ = mimetypes.guess_type(str(file_path))
        
        result = {
            "file": file_path.name,
            "type": mime_type or "unknown",
            "size_bytes": file_size,
            "size_readable": self._format_file_size(file_size),
            "metadata": {},
            "geo": {}
        }
        
        self.logger.info(f"🔍 Procesando: {file_path.name} ({self._format_file_size(file_size)})")
        self.logger.info(f"📋 Tipo MIME: {mime_type or 'Desconocido'}")
        
        try:
            # Determinar método de extracción basado en tipo de archivo
            if mime_type and mime_type.startswith('image/'):
                self.logger.debug("🖼️ Procesando como imagen...")
                result["metadata"] = self._extract_image_metadata(file_path)
                result["geo"] = self._extract_image_geo(file_path)
            elif mime_type and mime_type.startswith('audio/'):
                self.logger.debug("🎵 Procesando como audio...")
                result["metadata"] = self._extract_audio_metadata(file_path)
            elif mime_type and mime_type.startswith('video/'):
                self.logger.debug("🎥 Procesando como video...")
                result["metadata"] = self._extract_video_metadata(file_path)
            elif mime_type == 'application/pdf':
                self.logger.debug("📄 Procesando como PDF...")
                result["metadata"] = self._extract_pdf_metadata(file_path)
            elif file_path.suffix.lower() in ['.docx', '.xlsx', '.pptx']:
                self.logger.debug("📊 Procesando como documento Office...")
                result["metadata"] = self._extract_office_metadata(file_path)
            else:
                self.logger.warning(f"❓ Tipo no soportado: {mime_type or file_path.suffix}")
                result["metadata"] = {
                    "error": "Tipo de archivo no soportado",
                    "detected_type": mime_type,
                    "file_extension": file_path.suffix
                }
        
        except Exception as e:
            self.logger.error(f"💥 Error procesando archivo: {e}")
            result["metadata"] = {"error": str(e)}
        
        # Mostrar estadísticas si está en modo verbose
        if self.verbose:
            metadata_count = len([k for k in result["metadata"].keys() if not k.startswith("error")])
            geo_count = len(result["geo"])
            self._print_processing_stats(file_path, metadata_count, geo_count)
        
        return result
    
    def _format_file_size(self, size_bytes: int) -> str:
        """📏 Formatea el tamaño de archivo de forma legible"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.1f} TB"
    
    def _extract_image_metadata(self, file_path: Path) -> Dict[str, Any]:
        """🖼️ Extrae metadatos de imágenes con sistema robusto de fallback"""
        metadata = {}
        
        # Usar PIL como primera opción
        if PIL_AVAILABLE:
            try:
                with Image.open(file_path) as img:
                    # Información básica siempre disponible
                    metadata.update({
                        "width": img.width,
                        "height": img.height,
                        "format": img.format,
                        "mode": img.mode
                    })
                    
                    # EXIF data (solo si existe)
                    exif_data = None
                    if hasattr(img, '_getexif'):
                        exif_data = img._getexif()
                    elif hasattr(img, 'getexif'):
                        exif_data = img.getexif()
                    
                    if exif_data:
                        self.logger.debug(f"📷 Procesando {len(exif_data)} campos EXIF")
                        
                        for tag_id, value in exif_data.items():
                            try:
                                tag = TAGS.get(tag_id, tag_id)
                                
                                if tag == 'DateTime' and value:
                                    metadata["created_at"] = self._format_datetime(str(value))
                                elif tag == 'DateTimeOriginal' and value:
                                    metadata["created_at"] = self._format_datetime(str(value))
                                elif tag == 'Make' and value:
                                    metadata["camera_make"] = str(value).strip()
                                elif tag == 'Model' and value:
                                    metadata["camera_model"] = str(value).strip()
                                elif tag == 'ExposureTime' and value:
                                    metadata["exposure_time"] = self._format_exposure_time(value)
                                elif tag == 'FNumber' and value:
                                    metadata["f_number"] = float(value)
                                elif tag == 'ISOSpeedRatings' and value:
                                    metadata["iso"] = int(value)
                                elif tag == 'Orientation' and value:
                                    metadata["orientation"] = int(value)
                            except (ValueError, TypeError) as e:
                                self.logger.debug(f"⚠️ Error procesando tag {tag}: {e}")
                                continue
                    else:
                        self.logger.debug("📷 No se encontraron datos EXIF")
                
                self.logger.info(f"✅ PIL extrajo {len(metadata)} campos")
                return metadata
                
            except Exception as e:
                self.logger.warning(f"⚠️ Error con PIL: {e}")
        
        # Fallback a exifread
        if EXIFREAD_AVAILABLE:
            try:
                with open(file_path, 'rb') as f:
                    tags = exifread.process_file(f)
                    
                for tag, value in tags.items():
                    if 'DateTime' in tag:
                        metadata["created_at"] = self._format_datetime(str(value))
                    elif tag == 'Image Make':
                        metadata["camera_make"] = str(value)
                    elif tag == 'Image Model':
                        metadata["camera_model"] = str(value)
                    elif tag == 'EXIF ExposureTime':
                        metadata["exposure_time"] = str(value)
                    elif tag == 'EXIF FNumber':
                        metadata["f_number"] = float(str(value).split('/')[0]) / float(str(value).split('/')[1]) if '/' in str(value) else float(value)
                    elif tag == 'EXIF ISOSpeedRatings':
                        metadata["iso"] = int(value)
                
                self.logger.info(f"Metadatos extraídos con exifread: {len(metadata)} campos")
                
            except Exception as e:
                self.logger.warning(f"Error con exifread: {e}")
        
        if not metadata:
            metadata = {"error": "No se pudieron extraer metadatos (PIL y exifread no disponibles)"}
        
        return metadata
    
    def _extract_image_geo(self, file_path: Path) -> Dict[str, Any]:
        """Extrae información geográfica de imágenes"""
        geo_data = {}
        
        if PIL_AVAILABLE:
            try:
                with Image.open(file_path) as img:
                    if hasattr(img, '_getexif') and img._getexif():
                        exif = img._getexif()
                        gps_info = exif.get(34853)  # GPS tag
                        
                        if gps_info:
                            lat = self._get_decimal_coordinates(gps_info.get(2), gps_info.get(1))
                            lon = self._get_decimal_coordinates(gps_info.get(4), gps_info.get(3))
                            
                            if lat is not None and lon is not None:
                                geo_data.update({
                                    "lat": lat,
                                    "lon": lon,
                                    "maps_url": f"https://maps.google.com/?q={lat},{lon}"
                                })
                                
            except Exception as e:
                self.logger.warning(f"Error extrayendo coordenadas GPS: {e}")
        
        return geo_data
    
    def _get_decimal_coordinates(self, coords, ref):
        """Convierte coordenadas GPS a decimal"""
        if coords and ref:
            try:
                decimal_degrees = coords[0] + coords[1]/60 + coords[2]/3600
                if ref in ['S', 'W']:
                    decimal_degrees = -decimal_degrees
                return decimal_degrees
            except:
                return None
        return None
    
    def _extract_audio_metadata(self, file_path: Path) -> Dict[str, Any]:
        """Extrae metadatos de archivos de audio"""
        metadata = {}
        
        if MUTAGEN_AVAILABLE:
            try:
                audio_file = MutagenFile(file_path)
                if audio_file is not None:
                    # Información básica
                    if hasattr(audio_file, 'info'):
                        metadata.update({
                            "duration": round(audio_file.info.length, 2),
                            "bitrate": getattr(audio_file.info, 'bitrate', None),
                            "sample_rate": getattr(audio_file.info, 'sample_rate', None),
                            "channels": getattr(audio_file.info, 'channels', None)
                        })
                    
                    # Tags comunes
                    if 'TIT2' in audio_file:  # MP3
                        metadata["title"] = str(audio_file['TIT2'])
                    if 'TPE1' in audio_file:
                        metadata["artist"] = str(audio_file['TPE1'])
                    if 'TALB' in audio_file:
                        metadata["album"] = str(audio_file['TALB'])
                    if 'TDRC' in audio_file:
                        metadata["year"] = str(audio_file['TDRC'])
                    
                    # Para otros formatos
                    if hasattr(audio_file, 'tags') and audio_file.tags:
                        for key, value in audio_file.tags.items():
                            if isinstance(value, list) and len(value) > 0:
                                value = value[0]
                            metadata[key.lower()] = str(value)
                
                self.logger.info(f"Metadatos de audio extraídos: {len(metadata)} campos")
                
            except Exception as e:
                self.logger.warning(f"Error extrayendo metadatos de audio: {e}")
                metadata = {"error": str(e)}
        else:
            metadata = {"error": "Mutagen no disponible"}
        
        return metadata
    
    def _extract_video_metadata(self, file_path: Path) -> Dict[str, Any]:
        """Extrae metadatos de archivos de video"""
        metadata = {}
        
        if MUTAGEN_AVAILABLE:
            try:
                video_file = MutagenFile(file_path)
                if video_file is not None and hasattr(video_file, 'info'):
                    metadata.update({
                        "duration": round(video_file.info.length, 2),
                        "bitrate": getattr(video_file.info, 'bitrate', None)
                    })
                
                self.logger.info(f"Metadatos de video extraídos: {len(metadata)} campos")
                
            except Exception as e:
                self.logger.warning(f"Error extrayendo metadatos de video: {e}")
                metadata = {"error": str(e)}
        else:
            metadata = {"error": "Mutagen no disponible para video"}
        
        return metadata
    
    def _extract_pdf_metadata(self, file_path: Path) -> Dict[str, Any]:
        """Extrae metadatos de archivos PDF"""
        metadata = {}
        
        if PYPDF2_AVAILABLE:
            try:
                with open(file_path, 'rb') as f:
                    reader = PyPDF2.PdfReader(f)
                    
                    if reader.metadata:
                        metadata.update({
                            "title": reader.metadata.get('/Title', ''),
                            "author": reader.metadata.get('/Author', ''),
                            "subject": reader.metadata.get('/Subject', ''),
                            "creator": reader.metadata.get('/Creator', ''),
                            "producer": reader.metadata.get('/Producer', ''),
                            "creation_date": self._format_pdf_date(reader.metadata.get('/CreationDate')),
                            "modification_date": self._format_pdf_date(reader.metadata.get('/ModDate'))
                        })
                    
                    metadata["pages"] = len(reader.pages)
                
                self.logger.info(f"Metadatos de PDF extraídos: {len(metadata)} campos")
                
            except Exception as e:
                self.logger.warning(f"Error extrayendo metadatos de PDF: {e}")
                metadata = {"error": str(e)}
        else:
            metadata = {"error": "PyPDF2 no disponible"}
        
        return metadata
    
    def _extract_office_metadata(self, file_path: Path) -> Dict[str, Any]:
        """Extrae metadatos de documentos de Office"""
        metadata = {}
        
        if file_path.suffix.lower() == '.docx' and DOCX_AVAILABLE:
            try:
                doc = DocxDocument(file_path)
                props = doc.core_properties
                
                metadata.update({
                    "title": props.title or '',
                    "author": props.author or '',
                    "subject": props.subject or '',
                    "created": self._format_datetime_obj(props.created),
                    "modified": self._format_datetime_obj(props.modified),
                    "category": props.category or '',
                    "comments": props.comments or ''
                })
                
                self.logger.info(f"Metadatos de DOCX extraídos: {len(metadata)} campos")
                
            except Exception as e:
                self.logger.warning(f"Error extrayendo metadatos de DOCX: {e}")
                metadata = {"error": str(e)}
        
        elif file_path.suffix.lower() == '.xlsx' and OPENPYXL_AVAILABLE:
            try:
                wb = load_workbook(file_path, read_only=True)
                props = wb.properties
                
                metadata.update({
                    "title": props.title or '',
                    "creator": props.creator or '',
                    "subject": props.subject or '',
                    "created": self._format_datetime_obj(props.created),
                    "modified": self._format_datetime_obj(props.modified)
                })
                
                metadata["worksheets"] = len(wb.worksheets)
                wb.close()
                
                self.logger.info(f"Metadatos de XLSX extraídos: {len(metadata)} campos")
                
            except Exception as e:
                self.logger.warning(f"Error extrayendo metadatos de XLSX: {e}")
                metadata = {"error": str(e)}
        
        else:
            metadata = {"error": f"Formato {file_path.suffix} no soportado o bibliotecas no disponibles"}
        
        return metadata
    
    def _format_datetime(self, date_str: str) -> str:
        """📅 Formatea fechas a ISO8601 con múltiples formatos soportados"""
        if not date_str or date_str.strip() == '':
            return ""
            
        date_str = str(date_str).strip()
        
        # Lista de formatos comunes a intentar
        formats_to_try = [
            "%Y:%m:%d %H:%M:%S",      # EXIF estándar
            "%Y-%m-%d %H:%M:%S",      # ISO estándar
            "%Y:%m:%d",               # Solo fecha EXIF
            "%Y-%m-%d",               # Solo fecha ISO
            "%Y%m%d%H%M%S",          # Formato compacto
            "%d/%m/%Y %H:%M:%S",     # Formato europeo
            "%m/%d/%Y %H:%M:%S",     # Formato americano
        ]
        
        for fmt in formats_to_try:
            try:
                dt = datetime.strptime(date_str, fmt)
                return dt.isoformat() + "Z"
            except ValueError:
                continue
        
        # Si no funciona ningún formato, devolver original con advertencia
        self.logger.debug(f"⚠️ No se pudo parsear fecha: {date_str}")
        return date_str
    
    def _format_datetime_obj(self, dt_obj) -> str:
        """Formatea objetos datetime a ISO8601"""
        if dt_obj:
            return dt_obj.isoformat() + "Z"
        return ""
    
    def _format_pdf_date(self, pdf_date) -> str:
        """Formatea fechas de PDF"""
        if pdf_date:
            try:
                # Formato PDF: "D:YYYYMMDDHHmmSSOHH'mm'"
                date_str = str(pdf_date).replace("D:", "")[:14]
                dt = datetime.strptime(date_str, "%Y%m%d%H%M%S")
                return dt.isoformat() + "Z"
            except:
                return str(pdf_date)
        return ""
    
    def _format_exposure_time(self, exposure) -> str:
        """📸 Formatea tiempo de exposición con diferentes tipos soportados"""
        try:
            if isinstance(exposure, tuple) and len(exposure) == 2:
                numerator, denominator = exposure
                if denominator != 0:
                    if numerator == 1:
                        return f"1/{denominator}"
                    else:
                        return f"{numerator}/{denominator}"
            elif isinstance(exposure, (int, float)):
                if exposure >= 1:
                    return f"{exposure}s"
                else:
                    return f"1/{int(1/exposure)}"
            elif isinstance(exposure, str):
                # Ya está formateado
                return exposure
            else:
                return str(exposure)
        except (ZeroDivisionError, ValueError, TypeError):
            return str(exposure)


def download_file(url: str, allow_download: bool = False) -> str:
    """
    🌐 Descarga un archivo temporalmente si está permitido
    
    Args:
        url: URL del archivo a descargar
        allow_download: Si se permite la descarga
        
    Returns:
        Ruta del archivo temporal descargado
        
    Raises:
        ValueError: Si no se permite la descarga
        Exception: Si falla la descarga
    """
    if not allow_download:
        raise ValueError("🚫 Descarga no autorizada. Use --allow-download para permitir descargas.")
    
    try:
        # Validar URL básica
        if not url.startswith(('http://', 'https://')):
            raise ValueError(f"❌ URL inválida: {url}")
        
        # Realizar descarga con timeout
        request = urllib.request.Request(url)
        request.add_header('User-Agent', 'METADATOS_BOT/1.0.0')
        
        with urllib.request.urlopen(request, timeout=30) as response:
            # Verificar tipo de contenido
            content_type = response.headers.get('content-type', '')
            content_length = response.headers.get('content-length')
            
            # Límite de tamaño (50MB)
            if content_length and int(content_length) > 50 * 1024 * 1024:
                raise ValueError("❌ Archivo demasiado grande (máximo 50MB)")
                
            content = response.read()
            
        # Crear archivo temporal con extensión apropiada
        suffix = Path(url).suffix or '.tmp'
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(content)
            return tmp.name
            
    except urllib.error.URLError as e:
        raise Exception(f"🌐 Error de conectividad: {e}")
    except urllib.error.HTTPError as e:
        raise Exception(f"🔗 Error HTTP {e.code}: {e.reason}")
    except Exception as e:
        raise Exception(f"💥 Error descargando archivo: {e}")


def format_output(data: Dict[str, Any], format_type: str) -> str:
    """
    🎨 Formatea la salida según el tipo especificado con estilo profesional
    
    Args:
        data: Diccionario con los metadatos extraídos
        format_type: Tipo de formato (json, csv, table)
        
    Returns:
        String formateado según el tipo solicitado
    """
    
    if format_type == 'json':
        # JSON con formato profesional
        return json.dumps(data, indent=2, ensure_ascii=False, sort_keys=True)
    
    elif format_type == 'csv':
        # CSV optimizado para Excel/Google Sheets
        output = io.StringIO()
        writer = csv.writer(output)
        
        # Headers descriptivos
        headers = ['Campo', 'Valor', 'Categoría']
        writer.writerow(headers)
        
        # Información básica del archivo
        writer.writerow(['Nombre del archivo', data.get('file', ''), 'Información básica'])
        writer.writerow(['Tipo MIME', data.get('type', ''), 'Información básica'])
        writer.writerow(['Tamaño', data.get('size_readable', ''), 'Información básica'])
        writer.writerow(['Tamaño (bytes)', data.get('size_bytes', ''), 'Información técnica'])
        
        # Metadatos específicos
        for key, value in data.get('metadata', {}).items():
            category = '⚠️ Error' if key == 'error' else '📊 Metadatos'
            writer.writerow([key, str(value), category])
        
        # Información geográfica
        for key, value in data.get('geo', {}).items():
            writer.writerow([key, str(value), '🌍 Geolocalización'])
        
        return output.getvalue()
    
    elif format_type == 'table':
        # Tabla con diseño profesional
        lines = []
        
        # Header principal
        lines.append("╔" + "═" * 68 + "╗")
        lines.append(f"║{'🤖 METADATOS_BOT - REPORTE DE ANÁLISIS':^68}║")
        lines.append("╠" + "═" * 68 + "╣")
        
        # Información básica
        lines.append(f"║ 📁 Archivo: {data.get('file', 'N/A'):<53} ║")
        lines.append(f"║ 📋 Tipo: {data.get('type', 'N/A'):<56} ║")
        lines.append(f"║ 📏 Tamaño: {data.get('size_readable', 'N/A'):<55} ║")
        lines.append("╠" + "═" * 68 + "╣")
        
        # Metadatos
        metadata = data.get('metadata', {})
        if metadata and not (len(metadata) == 1 and 'error' in metadata):
            lines.append("║ 📊 METADATOS EXTRAÍDOS:" + " " * 44 + "║")
            lines.append("╠" + "─" * 68 + "╣")
            
            for key, value in metadata.items():
                if key != 'error':
                    # Truncar valores muy largos
                    str_value = str(value)
                    if len(str_value) > 45:
                        str_value = str_value[:42] + "..."
                    
                    formatted_key = key.replace('_', ' ').title()
                    line = f"║ {formatted_key:<25}: {str_value:<40} ║"
                    lines.append(line)
        
        # Información geográfica
        geo_data = data.get('geo', {})
        if geo_data:
            lines.append("╠" + "─" * 68 + "╣")
            lines.append("║ 🌍 INFORMACIÓN GEOGRÁFICA:" + " " * 39 + "║")
            lines.append("╠" + "─" * 68 + "╣")
            
            for key, value in geo_data.items():
                formatted_key = key.replace('_', ' ').title()
                str_value = str(value)
                if len(str_value) > 40:
                    str_value = str_value[:37] + "..."
                line = f"║ {formatted_key:<25}: {str_value:<40} ║"
                lines.append(line)
        
        # Manejo de errores
        if 'error' in metadata:
            lines.append("╠" + "─" * 68 + "╣")
            lines.append("║ ⚠️  ERROR DETECTADO:" + " " * 46 + "║")
            lines.append("╠" + "─" * 68 + "╣")
            error_msg = str(metadata['error'])
            if len(error_msg) > 50:
                error_msg = error_msg[:47] + "..."
            lines.append(f"║ {error_msg:<66} ║")
        
        # Footer
        lines.append("╚" + "═" * 68 + "╝")
        
        return '\n'.join(lines)
    
    else:
        raise ValueError(f"❌ Formato no soportado: {format_type}. Use: json, csv, o table")


def print_banner():
    """🎨 Muestra el banner profesional del programa"""
    banner = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                          🤖 METADATOS_BOT v1.0.0                           ║
║                     Extractor Profesional de Metadatos                      ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  📸 Imágenes  🎵 Audio  🎥 Video  📄 PDFs  📊 Office  🌍 GPS  🔒 Seguro     ║
║                                                                              ║
║  👨‍💻 Desarrollado por: Alvaro Manzo                                          ║
║  🔗 GitHub: https://github.com/Alvaro-Manzo/METADATOS_BOT                  ║
╚══════════════════════════════════════════════════════════════════════════════╝
    """
    print(banner)

def main():
    """🚀 Función principal del CLI con interfaz profesional"""
    
    # Mostrar banner si no hay argumentos
    if len(sys.argv) == 1:
        print_banner()
        print("💡 Usa --help para ver todas las opciones disponibles\n")
    
    parser = argparse.ArgumentParser(
        description="🤖 METADATOS_BOT - Extractor Profesional de Metadatos",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
🌟 EJEMPLOS DE USO:
╭─────────────────────────────────────────────────────────────────╮
│  🔰 PRINCIPIANTES:                                             │
│  python main.py --file mi_foto.jpg                            │
│  python main.py --file documento.pdf --format table           │
│                                                                │
│  🎯 USUARIOS AVANZADOS:                                        │
│  python main.py --file archivo.mp3 --verbose --format csv     │
│  python main.py --url "https://ejemplo.com/imagen.jpg" \\      │
│                  --allow-download --format json               │
│                                                                │
│  💡 CASOS ESPECIALES:                                          │
│  python main.py --file *.jpg --format table  # Wildcards      │
│  python main.py --file imagen.jpg > resultados.json          │
╰─────────────────────────────────────────────────────────────────╯

📚 Documentación completa: https://github.com/Alvaro-Manzo/METADATOS_BOT
🐛 Reportar bugs: https://github.com/Alvaro-Manzo/METADATOS_BOT/issues
        """
    )
    
    # 📁 Argumentos de entrada (mutuamente exclusivos)
    input_group = parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument('--file', 
                           metavar='RUTA',
                           help='📁 Procesar archivo local (ej: --file imagen.jpg)')
    input_group.add_argument('--url', 
                           metavar='ENLACE',
                           help='🌐 Descargar y procesar desde URL')
    
    # ⚙️ Opciones de configuración  
    parser.add_argument('--allow-download', 
                       action='store_true',
                       help='✅ Autorizar descarga de archivos desde URLs (REQUERIDO para --url)')
    
    parser.add_argument('--format', 
                       choices=['json', 'csv', 'table'], 
                       default='json',
                       metavar='TIPO',
                       help='📊 Formato de salida: json (por defecto), csv (Excel), table (legible)')
    
    parser.add_argument('--verbose', '-v', 
                       action='store_true',
                       help='🔍 Modo detallado - Muestra proceso completo y estadísticas')
    
    parser.add_argument('--version',
                       action='version',
                       version='🤖 METADATOS_BOT v1.0.0 - by Alvaro Manzo')
    
    args = parser.parse_args()
    
    # 🚀 Inicialización
    start_time = datetime.now()
    
    # Mostrar banner solo si no es modo verbose (evitar duplicado)
    if not args.verbose and len(sys.argv) > 1:
        print("🤖 METADATOS_BOT v1.0.0 - Procesando archivo...\n")
    
    # Crear extractor con configuración
    extractor = MetadataExtractor(verbose=args.verbose)
    
    try:
        # 📁 Determinar archivo a procesar
        file_path = args.file
        temp_file = None
        
        if args.url:
            if args.verbose:
                print(f"🌐 Descargando desde: {args.url}")
            temp_file = download_file(args.url, args.allow_download)
            file_path = temp_file
            if args.verbose:
                print(f"💾 Archivo temporal creado: {temp_file}")
        
        # 🔍 Extraer metadatos
        if args.verbose:
            print(f"⚡ Iniciando extracción de metadatos...")
        
        metadata = extractor.extract_metadata(file_path)
        
        # 📊 Formatear y mostrar salida
        output = format_output(metadata, args.format)
        print(output)
        
        # 📈 Estadísticas finales (solo en modo verbose)
        if args.verbose:
            end_time = datetime.now()
            processing_time = (end_time - start_time).total_seconds()
            
            metadata_count = len([k for k in metadata.get("metadata", {}).keys() if not k.startswith("error")])
            has_geo = len(metadata.get("geo", {})) > 0
            
            print(f"""
{'='*60}
✅ PROCESAMIENTO COMPLETADO EXITOSAMENTE
{'='*60}
📊 Estadísticas:
   📁 Archivo: {metadata.get('file', 'N/A')}
   📏 Tamaño: {metadata.get('size_readable', 'N/A')}
   🔍 Metadatos extraídos: {metadata_count} campos
   🌍 Datos GPS: {'Sí' if has_geo else 'No'}
   ⏱️  Tiempo de procesamiento: {processing_time:.2f} segundos
   
🎯 Formato de salida: {args.format.upper()}
{'='*60}
            """)
        
    except KeyboardInterrupt:
        print("\n⏹️  Operación cancelada por el usuario", file=sys.stderr)
        sys.exit(130)
    
    except Exception as e:
        error_emoji = "💥" if args.verbose else "❌"
        print(f"{error_emoji} Error: {e}", file=sys.stderr)
        
        if args.verbose:
            import traceback
            print("\n🔧 Información técnica del error:")
            print("─" * 40)
            traceback.print_exc()
            print("─" * 40)
            print("💡 Sugerencias:")
            print("   • Verifica que el archivo existe y no está corrupto")
            print("   • Asegúrate de tener permisos de lectura")
            print("   • Comprueba que tienes las bibliotecas instaladas")
            print("   • Reporta este bug en: https://github.com/Alvaro-Manzo/METADATOS_BOT/issues")
        
        sys.exit(1)
    
    finally:
        # 🧹 Limpiar archivo temporal
        if 'temp_file' in locals() and temp_file and os.path.exists(temp_file):
            try:
                os.unlink(temp_file)
                if args.verbose:
                    print(f"🗑️  Archivo temporal eliminado: {temp_file}")
            except Exception as e:
                if args.verbose:
                    print(f"⚠️  No se pudo eliminar archivo temporal: {e}")


if __name__ == '__main__':
    main()
