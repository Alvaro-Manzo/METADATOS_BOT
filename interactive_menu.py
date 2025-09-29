#!/usr/bin/env python3
"""
🎮 Menú Interactivo Profesional - METADATOS_BOT
===============================================

Interfaz guiada paso a paso para usuarios de todos los niveles.
Súper fácil de usar, solo tienes que elegir números.

Autor: Alvaro Manzo
Versión: 2.0.0 Pro
"""

import os
import sys
import time
import json
from pathlib import Path
from typing import Optional, Dict, Any

# Importar el extractor principal
try:
    from main import MetadataExtractor, format_output
except ImportError:
    print("❌ Error: No se pudo importar el extractor principal.")
    sys.exit(1)

class InteractiveMenu:
    """🎮 Clase principal del menú interactivo"""
    
    def __init__(self):
        self.extractor = None
        self.last_results = None
        self.settings = {
            'default_format': 'table',
            'verbose_mode': False,
            'auto_save': False,
            'save_location': str(Path.home() / 'Desktop')
        }
        self.load_settings()
    
    def clear_screen(self):
        """🧹 Limpia la pantalla"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self):
        """🎨 Imprime el header del menú interactivo"""
        self.clear_screen()
        header = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                      🎮 MENÚ INTERACTIVO PROFESIONAL                        ║
║                         METADATOS_BOT v2.0.0 Pro                           ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Interfaz súper fácil • Solo elige números • Sin comandos complicados      ║
╚══════════════════════════════════════════════════════════════════════════════╝
        """
        print(header)
    
    def run(self):
        """🚀 Ejecuta el menú principal"""
        while True:
            try:
                self.show_main_menu()
            except KeyboardInterrupt:
                print("\n\n👋 ¡Saliendo del menú interactivo!")
                break
            except Exception as e:
                print(f"\n💥 Error: {e}")
                input("Presiona Enter para continuar...")
    
    def show_main_menu(self):
        """📋 Muestra el menú principal"""
        self.print_header()
        
        menu = """
🎯 ¿QUÉ QUIERES HACER HOY?

┌─────────────────────────────────────────────────────────────────────────────┐
│                              📁 ANALIZAR ARCHIVOS                          │
├─────────────────────────────────────────────────────────────────────────────┤
│  1️⃣  📸 Analizar una imagen (JPG, PNG, TIFF, etc.)                        │
│  2️⃣  🎵 Analizar archivo de audio (MP3, WAV, FLAC)                        │
│  3️⃣  🎥 Analizar archivo de video (MP4, MOV, AVI)                         │
│  4️⃣  📄 Analizar documento PDF                                            │
│  5️⃣  📊 Analizar documento Office (Word, Excel, PowerPoint)               │
│  6️⃣  🤖 Análisis automático (detecta el tipo)                            │
├─────────────────────────────────────────────────────────────────────────────┤
│                             🌐 ARCHIVOS ONLINE                             │
├─────────────────────────────────────────────────────────────────────────────┤
│  7️⃣  🔗 Descargar y analizar desde URL                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                              ⚙️ HERRAMIENTAS                              │
├─────────────────────────────────────────────────────────────────────────────┤
│  8️⃣  📊 Ver últimos resultados                                            │
│  9️⃣  💾 Guardar resultados en archivo                                     │
│  🔧 S  ⚙️ Configuración y preferencias                                    │
│  📚 H  📖 Ayuda y tutoriales                                              │
│  ← B   🔙 Volver al menú principal                                         │
│  ❌ Q  🚪 Salir del programa                                               │
└─────────────────────────────────────────────────────────────────────────────┘
        """
        
        print(menu)
        self.show_current_settings()
        
        choice = input("\n👉 Elige una opción: ").strip().lower()
        
        # Mapeo de opciones
        actions = {
            '1': lambda: self.analyze_file('image'),
            '2': lambda: self.analyze_file('audio'), 
            '3': lambda: self.analyze_file('video'),
            '4': lambda: self.analyze_file('pdf'),
            '5': lambda: self.analyze_file('office'),
            '6': lambda: self.analyze_file('auto'),
            '7': self.analyze_url,
            '8': self.show_last_results,
            '9': self.save_results,
            's': self.show_settings_menu,
            'h': self.show_help,
            'b': self.exit_to_main,
            'q': self.quit_program
        }
        
        if choice in actions:
            actions[choice]()
        else:
            print("❌ Opción no válida. Intenta de nuevo.")
            time.sleep(1.5)
    
    def show_current_settings(self):
        """⚙️ Muestra la configuración actual"""
        print(f"""
📋 Configuración actual:
   📊 Formato: {self.settings['default_format'].upper()}
   🔍 Modo detallado: {'✅ Activado' if self.settings['verbose_mode'] else '❌ Desactivado'}
   💾 Auto-guardar: {'✅ Activado' if self.settings['auto_save'] else '❌ Desactivado'}
        """)
    
    def analyze_file(self, file_type: str):
        """📁 Analiza un archivo del tipo especificado"""
        self.print_header()
        
        # Mensajes específicos por tipo
        type_messages = {
            'image': "📸 ANALIZADOR DE IMÁGENES",
            'audio': "🎵 ANALIZADOR DE AUDIO", 
            'video': "🎥 ANALIZADOR DE VIDEO",
            'pdf': "📄 ANALIZADOR DE PDF",
            'office': "📊 ANALIZADOR DE DOCUMENTOS OFFICE",
            'auto': "🤖 ANALIZADOR AUTOMÁTICO"
        }
        
        print(f"\n{type_messages.get(file_type, '📁 ANALIZADOR DE ARCHIVOS')}")
        print("─" * 60)
        
        # Pedir ruta del archivo
        print("\n💡 Puedes:")
        print("   • Escribir la ruta completa del archivo")
        print("   • Escribir solo el nombre si está en la carpeta actual")
        print("   • Presionar Enter para abrir explorador de archivos")
        
        file_path = input("\n📁 Ruta del archivo (o Enter para explorador): ").strip()
        
        if not file_path:
            file_path = self.file_explorer()
            if not file_path:
                return
        
        # Verificar que el archivo existe
        if not os.path.exists(file_path):
            print(f"\n❌ Archivo no encontrado: {file_path}")
            self.ask_try_again()
            return
        
        # Mostrar información del archivo
        self.show_file_info(file_path)
        
        # Confirmar análisis
        if not self.confirm_analysis():
            return
        
        # Realizar análisis
        self.perform_analysis(file_path)
    
    def file_explorer(self) -> Optional[str]:
        """📂 Explorador de archivos simple"""
        print("\n📂 EXPLORADOR DE ARCHIVOS")
        print("─" * 40)
        
        current_dir = Path.cwd()
        
        while True:
            print(f"\n📍 Carpeta actual: {current_dir}")
            
            # Listar contenido
            items = list(current_dir.iterdir())
            folders = [item for item in items if item.is_dir()]
            files = [item for item in items if item.is_file()]
            
            print("\n📁 Carpetas:")
            for i, folder in enumerate(folders[:10], 1):
                print(f"   {i:2d}. 📁 {folder.name}")
            
            print("\n📄 Archivos:")
            for i, file in enumerate(files[:15], 11):
                size = self.format_file_size(file.stat().st_size)
                print(f"   {i:2d}. 📄 {file.name} ({size})")
            
            print(f"\n🔧 Opciones especiales:")
            print(f"   ⬆️  .. (Carpeta superior)")
            print(f"   🏠 home (Ir a carpeta personal)")
            print(f"   📱 desk (Ir al escritorio)")
            print(f"   ❌ cancel (Cancelar)")
            
            choice = input("\n👉 Elige número o comando: ").strip().lower()
            
            try:
                if choice == 'cancel':
                    return None
                elif choice == '..':
                    current_dir = current_dir.parent
                elif choice == 'home':
                    current_dir = Path.home()
                elif choice == 'desk':
                    current_dir = Path.home() / 'Desktop'
                elif choice.isdigit():
                    idx = int(choice) - 1
                    if 0 <= idx < len(folders):
                        current_dir = folders[idx]
                    elif 10 <= idx < 10 + len(files):
                        return str(files[idx - 10])
                    else:
                        print("❌ Número inválido")
                        time.sleep(1)
                else:
                    print("❌ Opción no reconocida")
                    time.sleep(1)
                    
            except (ValueError, IndexError):
                print("❌ Selección inválida")
                time.sleep(1)
    
    def format_file_size(self, size_bytes: int) -> str:
        """📏 Formatea el tamaño de archivo"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.1f} TB"
    
    def show_file_info(self, file_path: str):
        """ℹ️ Muestra información básica del archivo"""
        path = Path(file_path)
        stats = path.stat()
        
        print(f"\n📋 INFORMACIÓN DEL ARCHIVO:")
        print("─" * 40)
        print(f"   📁 Nombre: {path.name}")
        print(f"   📏 Tamaño: {self.format_file_size(stats.st_size)}")
        print(f"   📅 Modificado: {time.ctime(stats.st_mtime)}")
        print(f"   📂 Ubicación: {path.parent}")
    
    def confirm_analysis(self) -> bool:
        """✅ Confirma si proceder con el análisis"""
        print(f"\n🚀 ¿Proceder con el análisis?")
        print(f"   📊 Formato de salida: {self.settings['default_format'].upper()}")
        print(f"   🔍 Modo detallado: {'Sí' if self.settings['verbose_mode'] else 'No'}")
        
        choice = input("\n👉 ¿Continuar? (s/n): ").strip().lower()
        return choice in ['s', 'sí', 'si', 'y', 'yes', '']
    
    def perform_analysis(self, file_path: str):
        """🔍 Realiza el análisis del archivo"""
        print(f"\n🔍 ANALIZANDO ARCHIVO...")
        print("─" * 40)
        
        try:
            # Crear extractor si no existe
            if not self.extractor:
                self.extractor = MetadataExtractor(verbose=self.settings['verbose_mode'])
            
            # Mostrar progreso
            print("⚡ Extrayendo metadatos...", end="", flush=True)
            for i in range(3):
                time.sleep(0.5)
                print(".", end="", flush=True)
            print(" ✅")
            
            # Extraer metadatos
            results = self.extractor.extract_metadata(file_path)
            self.last_results = results
            
            # Mostrar resultados
            print("\n📊 RESULTADOS DEL ANÁLISIS:")
            print("═" * 60)
            
            formatted_output = format_output(results, self.settings['default_format'])
            print(formatted_output)
            
            # Estadísticas rápidas
            metadata_count = len([k for k in results.get('metadata', {}).keys() if not k.startswith('error')])
            has_geo = len(results.get('geo', {})) > 0
            
            print(f"\n📈 RESUMEN:")
            print(f"   ✅ Metadatos encontrados: {metadata_count}")
            print(f"   🌍 Datos GPS: {'Sí' if has_geo else 'No'}")
            print(f"   📁 Archivo: {results.get('file', 'N/A')}")
            print(f"   📏 Tamaño: {results.get('size_readable', 'N/A')}")
            
            # Auto-guardar si está habilitado
            if self.settings['auto_save']:
                self.auto_save_results()
                
        except Exception as e:
            print(f"\n💥 Error durante el análisis: {e}")
        
        self.show_post_analysis_menu()
    
    def show_post_analysis_menu(self):
        """📋 Menú después del análisis"""
        print(f"\n🎯 ¿QUÉ QUIERES HACER AHORA?")
        print("─" * 40)
        print("   1️⃣  💾 Guardar resultados en archivo")
        print("   2️⃣  📊 Cambiar formato y ver de nuevo")
        print("   3️⃣  📁 Analizar otro archivo")
        print("   4️⃣  🔙 Volver al menú principal")
        
        choice = input("\n👉 Elige una opción (1-4): ").strip()
        
        if choice == '1':
            self.save_results()
        elif choice == '2':
            self.change_format_and_show()
        elif choice == '3':
            return  # Volver al menú principal
        elif choice == '4':
            return
        else:
            print("❌ Opción inválida")
            time.sleep(1)
            self.show_post_analysis_menu()
    
    def analyze_url(self):
        """🌐 Analiza archivo desde URL"""
        self.print_header()
        print("🌐 DESCARGA Y ANÁLISIS DESDE URL")
        print("─" * 50)
        
        print("\n💡 Ejemplos de URLs válidas:")
        print("   • https://ejemplo.com/imagen.jpg")
        print("   • https://sitio.com/documento.pdf")
        
        url = input("\n🔗 URL del archivo: ").strip()
        
        if not url:
            return
        
        print(f"\n⚠️  AVISO IMPORTANTE:")
        print(f"   Vas a descargar: {url}")
        print(f"   Solo descarga de sitios confiables.")
        
        confirm = input("\n👉 ¿Confirmar descarga? (s/n): ").strip().lower()
        
        if confirm not in ['s', 'sí', 'si', 'y', 'yes']:
            return
        
        try:
            print("\n🌐 Descargando archivo...")
            # Aquí usaríamos la función download_file del main.py
            # Por ahora, mostrar mensaje
            print("🔧 Funcionalidad en desarrollo...")
            
        except Exception as e:
            print(f"💥 Error descargando: {e}")
        
        input("\nPresiona Enter para continuar...")
    
    def show_last_results(self):
        """📊 Muestra los últimos resultados"""
        if not self.last_results:
            print("\n❌ No hay resultados previos para mostrar.")
            input("Presiona Enter para continuar...")
            return
        
        self.print_header()
        print("📊 ÚLTIMOS RESULTADOS ANALIZADOS")
        print("─" * 50)
        
        formatted_output = format_output(self.last_results, self.settings['default_format'])
        print(formatted_output)
        
        input("\nPresiona Enter para continuar...")
    
    def save_results(self):
        """💾 Guarda los resultados"""
        if not self.last_results:
            print("\n❌ No hay resultados para guardar.")
            input("Presiona Enter para continuar...")
            return
        
        self.print_header()
        print("💾 GUARDAR RESULTADOS")
        print("─" * 30)
        
        # Generar nombre de archivo
        base_name = self.last_results.get('file', 'resultado')
        base_name = Path(base_name).stem
        
        formats = {
            '1': ('json', f"{base_name}_metadatos.json"),
            '2': ('csv', f"{base_name}_metadatos.csv"), 
            '3': ('table', f"{base_name}_metadatos.txt")
        }
        
        print("📊 Formato de archivo:")
        print("   1️⃣  JSON (para programas)")
        print("   2️⃣  CSV (para Excel)")
        print("   3️⃣  Texto (para leer)")
        
        format_choice = input("\n👉 Elige formato (1-3): ").strip()
        
        if format_choice not in formats:
            print("❌ Formato inválido")
            return
        
        output_format, suggested_name = formats[format_choice]
        
        print(f"\n📁 Ubicación: {self.settings['save_location']}")
        filename = input(f"📝 Nombre de archivo [{suggested_name}]: ").strip() or suggested_name
        
        full_path = Path(self.settings['save_location']) / filename
        
        try:
            formatted_output = format_output(self.last_results, output_format)
            
            with open(full_path, 'w', encoding='utf-8') as f:
                f.write(formatted_output)
            
            print(f"\n✅ ¡Archivo guardado exitosamente!")
            print(f"📁 Ubicación: {full_path}")
            
        except Exception as e:
            print(f"\n💥 Error guardando archivo: {e}")
        
        input("\nPresiona Enter para continuar...")
    
    def change_format_and_show(self):
        """📊 Cambia formato y muestra resultados"""
        if not self.last_results:
            return
        
        print("\n📊 Cambiar formato de visualización:")
        print("   1️⃣  Tabla (fácil de leer)")
        print("   2️⃣  JSON (para programas)")  
        print("   3️⃣  CSV (para Excel)")
        
        choice = input("\n👉 Elige formato (1-3): ").strip()
        
        format_map = {'1': 'table', '2': 'json', '3': 'csv'}
        
        if choice in format_map:
            new_format = format_map[choice]
            formatted_output = format_output(self.last_results, new_format)
            
            self.clear_screen()
            print(f"📊 RESULTADOS EN FORMATO {new_format.upper()}")
            print("─" * 50)
            print(formatted_output)
            
            input("\nPresiona Enter para continuar...")
    
    def show_settings_menu(self):
        """⚙️ Menú de configuración"""
        while True:
            self.print_header()
            print("⚙️ CONFIGURACIÓN Y PREFERENCIAS")
            print("─" * 50)
            
            print(f"\n📋 Configuración actual:")
            print(f"   1️⃣  📊 Formato por defecto: {self.settings['default_format'].upper()}")
            print(f"   2️⃣  🔍 Modo detallado: {'✅ Activado' if self.settings['verbose_mode'] else '❌ Desactivado'}")
            print(f"   3️⃣  💾 Auto-guardar: {'✅ Activado' if self.settings['auto_save'] else '❌ Desactivado'}")
            print(f"   4️⃣  📁 Carpeta de guardado: {self.settings['save_location']}")
            
            print(f"\n🔧 Opciones:")
            print("   1-4. Cambiar configuración")
            print("   R. 🔄 Restaurar valores por defecto")
            print("   S. 💾 Guardar configuración")
            print("   B. 🔙 Volver al menú principal")
            
            choice = input("\n👉 Elige opción: ").strip().lower()
            
            if choice == '1':
                self.change_default_format()
            elif choice == '2':
                self.settings['verbose_mode'] = not self.settings['verbose_mode']
            elif choice == '3':
                self.settings['auto_save'] = not self.settings['auto_save']
            elif choice == '4':
                self.change_save_location()
            elif choice == 'r':
                self.restore_defaults()
            elif choice == 's':
                self.save_settings()
                print("✅ Configuración guardada!")
                time.sleep(1)
            elif choice == 'b':
                break
            else:
                print("❌ Opción inválida")
                time.sleep(1)
    
    def change_default_format(self):
        """📊 Cambia el formato por defecto"""
        formats = {'1': 'table', '2': 'json', '3': 'csv'}
        
        print("\n📊 Formato por defecto:")
        print("   1️⃣  Tabla (fácil de leer)")
        print("   2️⃣  JSON (para programas)")
        print("   3️⃣  CSV (para Excel)")
        
        choice = input("👉 Elige (1-3): ").strip()
        
        if choice in formats:
            self.settings['default_format'] = formats[choice]
            print(f"✅ Formato cambiado a {formats[choice].upper()}")
        else:
            print("❌ Opción inválida")
        
        time.sleep(1)
    
    def change_save_location(self):
        """📁 Cambia la ubicación de guardado"""
        print(f"\n📁 Ubicación actual: {self.settings['save_location']}")
        
        print("\n🎯 Opciones rápidas:")
        print("   1️⃣  🏠 Carpeta personal")
        print("   2️⃣  📱 Escritorio") 
        print("   3️⃣  📁 Documentos")
        print("   4️⃣  ✏️  Escribir ruta personalizada")
        
        choice = input("👉 Elige opción (1-4): ").strip()
        
        locations = {
            '1': str(Path.home()),
            '2': str(Path.home() / 'Desktop'),
            '3': str(Path.home() / 'Documents')
        }
        
        if choice in locations:
            self.settings['save_location'] = locations[choice]
            print(f"✅ Ubicación cambiada a {locations[choice]}")
        elif choice == '4':
            custom_path = input("📁 Escribe la ruta completa: ").strip()
            if os.path.exists(custom_path):
                self.settings['save_location'] = custom_path
                print("✅ Ubicación personalizada establecida")
            else:
                print("❌ Ruta no válida")
        else:
            print("❌ Opción inválida")
        
        time.sleep(1.5)
    
    def restore_defaults(self):
        """🔄 Restaura configuración por defecto"""
        confirm = input("⚠️  ¿Restaurar configuración por defecto? (s/n): ").strip().lower()
        
        if confirm in ['s', 'sí', 'si', 'y', 'yes']:
            self.settings = {
                'default_format': 'table',
                'verbose_mode': False,
                'auto_save': False,
                'save_location': str(Path.home() / 'Desktop')
            }
            print("✅ Configuración restaurada")
        
        time.sleep(1)
    
    def show_help(self):
        """📚 Muestra ayuda del menú interactivo"""
        self.clear_screen()
        help_text = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                        📚 AYUDA - MENÚ INTERACTIVO                         ║
╚══════════════════════════════════════════════════════════════════════════════╝

🎮 CÓMO USAR EL MENÚ INTERACTIVO:

   1️⃣  Solo tienes que elegir números - ¡súper fácil!
   2️⃣  El programa te guía paso a paso
   3️⃣  No necesitas memorizar comandos complicados
   4️⃣  Perfecto para principiantes y uso ocasional

🔍 TIPOS DE ANÁLISIS:

   📸 IMÁGENES → Extrae EXIF, GPS, información de cámara
   🎵 AUDIO → Artista, álbum, duración, calidad
   🎥 VIDEO → Codec, duración, resolución
   📄 PDF → Autor, fechas, propiedades del documento
   📊 OFFICE → Metadatos de Word, Excel, PowerPoint

📊 FORMATOS DE SALIDA:

   📋 TABLA → Fácil de leer, perfecto para pantalla
   📄 JSON → Para programadores y APIs
   📊 CSV → Para importar a Excel o Google Sheets

💡 CONSEJOS PRO:

   • Usa el explorador integrado si no sabes la ruta
   • Activa el modo detallado para más información  
   • Configura auto-guardado para no perder resultados
   • Los resultados se guardan automáticamente en memoria

❓ ¿PROBLEMAS?

   • Archivo no encontrado → Verifica la ruta
   • Sin metadatos → El archivo puede no tenerlos
   • Error de permisos → Ejecuta como administrador

        """
        print(help_text)
        input("📖 Presiona Enter para volver...")
    
    def ask_try_again(self):
        """🔄 Pregunta si intentar de nuevo"""
        retry = input("🔄 ¿Intentar con otro archivo? (s/n): ").strip().lower()
        if retry in ['s', 'sí', 'si', 'y', 'yes']:
            return True
        return False
    
    def auto_save_results(self):
        """💾 Guarda automáticamente los resultados"""
        if not self.last_results:
            return
        
        try:
            base_name = self.last_results.get('file', 'resultado')
            base_name = Path(base_name).stem
            filename = f"{base_name}_auto_{int(time.time())}.json"
            
            full_path = Path(self.settings['save_location']) / filename
            
            with open(full_path, 'w', encoding='utf-8') as f:
                json.dump(self.last_results, f, indent=2, ensure_ascii=False)
            
            print(f"💾 Auto-guardado: {filename}")
            
        except Exception as e:
            print(f"⚠️  Error en auto-guardado: {e}")
    
    def load_settings(self):
        """📥 Carga configuración desde archivo"""
        settings_file = Path.home() / '.metadatos_bot_settings.json'
        
        try:
            if settings_file.exists():
                with open(settings_file, 'r', encoding='utf-8') as f:
                    saved_settings = json.load(f)
                    self.settings.update(saved_settings)
        except Exception:
            pass  # Usar configuración por defecto
    
    def save_settings(self):
        """💾 Guarda configuración en archivo"""
        settings_file = Path.home() / '.metadatos_bot_settings.json'
        
        try:
            with open(settings_file, 'w', encoding='utf-8') as f:
                json.dump(self.settings, f, indent=2)
        except Exception as e:
            print(f"⚠️  Error guardando configuración: {e}")
    
    def exit_to_main(self):
        """🔙 Sale al menú principal"""
        print("\n🔙 Volviendo al menú principal...")
        from launcher import show_interface_menu
        show_interface_menu()
    
    def quit_program(self):
        """🚪 Sale del programa"""
        print("\n👋 ¡Gracias por usar METADATOS_BOT!")
        sys.exit(0)

if __name__ == '__main__':
    menu = InteractiveMenu()
    menu.run()
