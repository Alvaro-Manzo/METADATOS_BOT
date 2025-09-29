#!/usr/bin/env python3
"""
⚙️ Sistema de Configuración - METADATOS_BOT
==========================================

Sistema avanzado de configuración y personalización.

Autor: Alvaro Manzo
Versión: 2.0.0 Pro
"""

import os
import sys
import json
import time
from pathlib import Path

class SettingsManager:
    """⚙️ Gestor de configuración profesional"""
    
    def __init__(self):
        self.settings_dir = Path.home() / '.metadatos_bot'
        self.settings_file = self.settings_dir / 'config.json'
        self.ensure_settings_dir()
        self.settings = self.load_global_settings()
    
    def ensure_settings_dir(self):
        """📁 Asegura que existe el directorio de configuración"""
        self.settings_dir.mkdir(exist_ok=True)
    
    def clear_screen(self):
        """🧹 Limpia pantalla"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self):
        """🎨 Header del configurador"""
        self.clear_screen()
        header = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                    ⚙️ CONFIGURACIÓN AVANZADA - METADATOS_BOT                 ║
║                              v2.0.0 Pro                                     ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Personaliza completamente el comportamiento del bot según tus preferencias ║
╚══════════════════════════════════════════════════════════════════════════════╝
        """
        print(header)
    
    def run(self):
        """🚀 Ejecuta el configurador"""
        while True:
            try:
                self.show_main_config_menu()
            except KeyboardInterrupt:
                print("\n\n👋 Saliendo del configurador...")
                break
    
    def show_main_config_menu(self):
        """📋 Menú principal de configuración"""
        self.print_header()
        
        menu = """
🔧 CONFIGURACIÓN GLOBAL DEL SISTEMA

┌─────────────────────────────────────────────────────────────────────────────┐
│                            ⚙️ CONFIGURACIÓN GENERAL                         │
├─────────────────────────────────────────────────────────────────────────────┤
│  1️⃣  📊 Formato de salida por defecto                                     │
│  2️⃣  🔍 Modo verbose por defecto                                          │
│  3️⃣  💾 Carpeta de guardado automático                                    │
│  4️⃣  🌐 Configuración de red y descargas                                  │
│  5️⃣  🎨 Personalización visual                                            │
├─────────────────────────────────────────────────────────────────────────────┤
│                           🖥️ CONFIGURACIÓN POR INTERFAZ                     │
├─────────────────────────────────────────────────────────────────────────────┤
│  6️⃣  🎮 Configurar Menú Interactivo                                       │
│  7️⃣  🖱️ Configurar Drag & Drop                                            │
│  8️⃣  🖥️ Configurar Interfaz Gráfica                                       │
│  9️⃣  💻 Configurar CLI Avanzado                                           │
├─────────────────────────────────────────────────────────────────────────────┤
│                             🛠️ HERRAMIENTAS                                │
├─────────────────────────────────────────────────────────────────────────────┤
│  🔄 R  🔄 Restaurar configuración de fábrica                              │
│  📤 E  📤 Exportar configuración                                          │
│  📥 I  📥 Importar configuración                                          │
│  🔍 D  🔍 Diagnóstico del sistema                                         │
│  📊 S  📊 Estadísticas de uso                                             │
│  🔙 B  🔙 Volver al menú principal                                         │
│  ❌ Q  🚪 Salir                                                            │
└─────────────────────────────────────────────────────────────────────────────┘
        """
        
        print(menu)
        self.show_current_global_settings()
        
        choice = input("\n👉 Elige una opción: ").strip().lower()
        
        actions = {
            '1': self.configure_default_format,
            '2': self.configure_default_verbose,
            '3': self.configure_save_location,
            '4': self.configure_network,
            '5': self.configure_visual,
            '6': self.configure_interactive_menu,
            '7': self.configure_drag_drop,
            '8': self.configure_gui,
            '9': self.configure_cli,
            'r': self.restore_factory_settings,
            'e': self.export_settings,
            'i': self.import_settings,
            'd': self.system_diagnostics,
            's': self.usage_statistics,
            'b': self.return_to_main,
            'q': self.quit_configurator
        }
        
        if choice in actions:
            actions[choice]()
        else:
            print("❌ Opción inválida")
            time.sleep(1)
    
    def show_current_global_settings(self):
        """📊 Muestra configuración actual"""
        print(f"""
📋 Configuración Actual:
   📊 Formato por defecto: {self.settings.get('default_format', 'table').upper()}
   🔍 Modo verbose: {'✅ Activado' if self.settings.get('default_verbose', False) else '❌ Desactivado'}
   💾 Carpeta de guardado: {self.settings.get('default_save_location', '~/Desktop')}
   🌐 Descargas automáticas: {'✅ Permitidas' if self.settings.get('allow_downloads', False) else '❌ Requieren autorización'}
   🎨 Tema visual: {self.settings.get('visual_theme', 'Pro').title()}
        """)
    
    def load_global_settings(self) -> dict:
        """📥 Carga configuración global"""
        default_settings = {
            'default_format': 'table',
            'default_verbose': False,
            'default_save_location': str(Path.home() / 'Desktop'),
            'allow_downloads': False,
            'visual_theme': 'pro',
            'auto_save_enabled': False,
            'max_file_size_mb': 50,
            'timeout_seconds': 30,
            'show_progress_bars': True,
            'save_statistics': True
        }
        
        try:
            if self.settings_file.exists():
                with open(self.settings_file, 'r', encoding='utf-8') as f:
                    saved_settings = json.load(f)
                    default_settings.update(saved_settings)
        except Exception as e:
            print(f"⚠️ Error cargando configuración: {e}")
        
        return default_settings
    
    def save_global_settings(self):
        """💾 Guarda configuración global"""
        try:
            with open(self.settings_file, 'w', encoding='utf-8') as f:
                json.dump(self.settings, f, indent=2, ensure_ascii=False)
            print("✅ Configuración guardada exitosamente!")
        except Exception as e:
            print(f"❌ Error guardando configuración: {e}")
    
    def configure_default_format(self):
        """📊 Configurar formato por defecto"""
        self.print_header()
        print("📊 CONFIGURAR FORMATO POR DEFECTO")
        print("─" * 50)
        
        formats = {
            '1': ('table', 'Tabla - Fácil de leer en consola'),
            '2': ('json', 'JSON - Para programas y APIs'),
            '3': ('csv', 'CSV - Para Excel y hojas de cálculo')
        }
        
        print("📋 Formatos disponibles:")
        for key, (format_name, description) in formats.items():
            current = "← ACTUAL" if self.settings.get('default_format') == format_name else ""
            print(f"   {key}️⃣ {description} {current}")
        
        choice = input("\n👉 Elige formato (1-3): ").strip()
        
        if choice in formats:
            format_name, description = formats[choice]
            self.settings['default_format'] = format_name
            print(f"✅ Formato por defecto cambiado a: {description}")
            self.save_global_settings()
        else:
            print("❌ Opción inválida")
        
        time.sleep(2)
    
    def configure_network(self):
        """🌐 Configuración de red"""
        self.print_header()
        print("🌐 CONFIGURACIÓN DE RED Y DESCARGAS")
        print("─" * 50)
        
        print(f"📊 Configuración actual:")
        print(f"   🌐 Descargas automáticas: {'✅' if self.settings.get('allow_downloads', False) else '❌'}")
        print(f"   📏 Tamaño máximo: {self.settings.get('max_file_size_mb', 50)} MB")
        print(f"   ⏱️ Timeout: {self.settings.get('timeout_seconds', 30)} segundos")
        
        print(f"\n🔧 Opciones:")
        print(f"   1️⃣ Cambiar política de descargas")
        print(f"   2️⃣ Cambiar tamaño máximo de archivo") 
        print(f"   3️⃣ Cambiar timeout de conexión")
        print(f"   4️⃣ Volver")
        
        choice = input("\n👉 Elige (1-4): ").strip()
        
        if choice == '1':
            current = self.settings.get('allow_downloads', False)
            self.settings['allow_downloads'] = not current
            status = "permitidas" if not current else "requieren autorización"
            print(f"✅ Descargas ahora {status}")
            self.save_global_settings()
        elif choice == '2':
            try:
                size = int(input("📏 Tamaño máximo en MB (actual: {}): ".format(self.settings.get('max_file_size_mb', 50))))
                if 1 <= size <= 1000:
                    self.settings['max_file_size_mb'] = size
                    print(f"✅ Tamaño máximo cambiado a {size} MB")
                    self.save_global_settings()
                else:
                    print("❌ Tamaño debe estar entre 1 y 1000 MB")
            except ValueError:
                print("❌ Valor inválido")
        elif choice == '3':
            try:
                timeout = int(input("⏱️ Timeout en segundos (actual: {}): ".format(self.settings.get('timeout_seconds', 30))))
                if 5 <= timeout <= 300:
                    self.settings['timeout_seconds'] = timeout
                    print(f"✅ Timeout cambiado a {timeout} segundos")
                    self.save_global_settings()
                else:
                    print("❌ Timeout debe estar entre 5 y 300 segundos")
            except ValueError:
                print("❌ Valor inválido")
        
        if choice != '4':
            time.sleep(2)
    
    def system_diagnostics(self):
        """🔍 Diagnóstico del sistema"""
        self.print_header()
        print("🔍 DIAGNÓSTICO DEL SISTEMA")
        print("─" * 50)
        
        # Verificar Python
        python_version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
        print(f"🐍 Python: {python_version}")
        
        # Verificar bibliotecas
        libraries = [
            ('Pillow', 'PIL'),
            ('exifread', 'exifread'), 
            ('mutagen', 'mutagen'),
            ('PyPDF2', 'PyPDF2'),
            ('python-docx', 'docx'),
            ('openpyxl', 'openpyxl'),
            ('tkinter', 'tkinter')
        ]
        
        print(f"\n📚 Bibliotecas:")
        for name, import_name in libraries:
            try:
                __import__(import_name)
                print(f"   ✅ {name}: Disponible")
            except ImportError:
                print(f"   ❌ {name}: No encontrada")
        
        # Verificar archivos del sistema
        print(f"\n📄 Archivos del sistema:")
        required_files = [
            'main.py', 'launcher.py', 'interactive_menu.py', 
            'drag_drop.py', 'gui_interface.py', 'requirements.txt'
        ]
        
        for filename in required_files:
            if Path(filename).exists():
                print(f"   ✅ {filename}: Encontrado")
            else:
                print(f"   ❌ {filename}: No encontrado")
        
        # Información del sistema
        print(f"\n💻 Sistema:")
        print(f"   🖥️ OS: {os.name}")
        print(f"   📁 Directorio actual: {Path.cwd()}")
        print(f"   ⚙️ Configuración: {self.settings_dir}")
        
        input("\n📖 Presiona Enter para continuar...")
    
    def restore_factory_settings(self):
        """🔄 Restaura configuración de fábrica"""
        self.print_header()
        print("🔄 RESTAURAR CONFIGURACIÓN DE FÁBRICA")
        print("─" * 50)
        
        print("⚠️  ADVERTENCIA: Esto eliminará toda la configuración personalizada.")
        print("📋 Se restaurarán los valores por defecto para todas las interfaces.")
        
        confirm = input("\n🔄 ¿Continuar con la restauración? (s/n): ").strip().lower()
        
        if confirm in ['s', 'sí', 'si', 'y', 'yes']:
            # Eliminar archivos de configuración
            config_files = [
                self.settings_file,
                Path.home() / '.metadatos_bot_settings.json',
                Path.home() / '.metadatos_bot_dragdrop.json', 
                Path.home() / '.metadatos_bot_gui.json'
            ]
            
            deleted_count = 0
            for config_file in config_files:
                try:
                    if config_file.exists():
                        config_file.unlink()
                        deleted_count += 1
                except Exception as e:
                    print(f"⚠️ Error eliminando {config_file.name}: {e}")
            
            print(f"✅ Configuración restaurada!")
            print(f"🗑️ Archivos eliminados: {deleted_count}")
            
            # Recargar configuración por defecto
            self.settings = self.load_global_settings()
            
        else:
            print("❌ Restauración cancelada")
        
        time.sleep(2)
    
    def usage_statistics(self):
        """📊 Estadísticas de uso"""
        self.print_header()
        print("📊 ESTADÍSTICAS DE USO")
        print("─" * 50)
        
        # Esta sería una característica avanzada
        print("📈 Estadísticas disponibles:")
        print("   🔍 Archivos procesados esta sesión: N/A")
        print("   📊 Formato más utilizado: N/A") 
        print("   🎮 Interfaz más utilizada: N/A")
        print("   ⏱️ Tiempo promedio por archivo: N/A")
        
        print("\n💡 Esta funcionalidad estará disponible en futuras versiones.")
        print("📝 Se implementará un sistema de tracking opcional.")
        
        input("\n📖 Presiona Enter para continuar...")
    
    def export_settings(self):
        """📤 Exportar configuración"""
        self.print_header()
        print("📤 EXPORTAR CONFIGURACIÓN")
        print("─" * 50)
        
        export_path = Path.home() / 'Desktop' / 'metadatos_bot_config_backup.json'
        
        try:
            # Recopilar toda la configuración
            all_config = {
                'global_settings': self.settings,
                'export_date': time.time(),
                'version': '2.0.0'
            }
            
            # Agregar configuraciones específicas de interfaces si existen
            specific_configs = [
                (Path.home() / '.metadatos_bot_settings.json', 'interactive_menu'),
                (Path.home() / '.metadatos_bot_dragdrop.json', 'drag_drop'),
                (Path.home() / '.metadatos_bot_gui.json', 'gui_interface')
            ]
            
            for config_file, key in specific_configs:
                try:
                    if config_file.exists():
                        with open(config_file, 'r') as f:
                            all_config[key] = json.load(f)
                except:
                    pass
            
            with open(export_path, 'w', encoding='utf-8') as f:
                json.dump(all_config, f, indent=2, ensure_ascii=False)
            
            print(f"✅ Configuración exportada a:")
            print(f"📁 {export_path}")
            
        except Exception as e:
            print(f"❌ Error exportando: {e}")
        
        time.sleep(2)
    
    def import_settings(self):
        """📥 Importar configuración"""
        self.print_header()
        print("📥 IMPORTAR CONFIGURACIÓN")
        print("─" * 50)
        
        import_path = input("📁 Ruta del archivo de configuración: ").strip()
        
        if not import_path:
            return
        
        try:
            with open(import_path, 'r', encoding='utf-8') as f:
                imported_config = json.load(f)
            
            if 'global_settings' in imported_config:
                self.settings.update(imported_config['global_settings'])
                self.save_global_settings()
                print("✅ Configuración global importada")
            
            # Importar configuraciones específicas
            specific_configs = [
                ('interactive_menu', Path.home() / '.metadatos_bot_settings.json'),
                ('drag_drop', Path.home() / '.metadatos_bot_dragdrop.json'),
                ('gui_interface', Path.home() / '.metadatos_bot_gui.json')
            ]
            
            for key, config_file in specific_configs:
                if key in imported_config:
                    try:
                        with open(config_file, 'w', encoding='utf-8') as f:
                            json.dump(imported_config[key], f, indent=2)
                        print(f"✅ Configuración de {key} importada")
                    except Exception as e:
                        print(f"⚠️ Error importando {key}: {e}")
            
            print("🎉 Importación completada!")
            
        except Exception as e:
            print(f"❌ Error importando configuración: {e}")
        
        time.sleep(2)
    
    # Métodos de configuración específica (simplificados)
    def configure_interactive_menu(self):
        """🎮 Configurar menú interactivo"""
        print("🎮 Configuración del menú interactivo - En desarrollo")
        time.sleep(1)
    
    def configure_drag_drop(self):
        """🖱️ Configurar drag & drop"""
        print("🖱️ Configuración drag & drop - En desarrollo")
        time.sleep(1)
    
    def configure_gui(self):
        """🖥️ Configurar GUI"""
        print("🖥️ Configuración GUI - En desarrollo")
        time.sleep(1)
    
    def configure_cli(self):
        """💻 Configurar CLI"""
        print("💻 Configuración CLI - En desarrollo")
        time.sleep(1)
    
    def configure_default_verbose(self):
        """🔍 Configurar modo verbose por defecto"""
        current = self.settings.get('default_verbose', False)
        self.settings['default_verbose'] = not current
        status = "activado" if not current else "desactivado"
        print(f"✅ Modo verbose por defecto {status}")
        self.save_global_settings()
        time.sleep(1)
    
    def configure_save_location(self):
        """💾 Configurar ubicación de guardado"""
        print("💾 Configuración de ubicación - En desarrollo")
        time.sleep(1)
    
    def configure_visual(self):
        """🎨 Configurar aspecto visual"""
        print("🎨 Configuración visual - En desarrollo")
        time.sleep(1)
    
    def return_to_main(self):
        """🔙 Volver al menú principal"""
        try:
            from launcher import show_interface_menu
            show_interface_menu()
        except:
            print("🔙 Volviendo al launcher...")
            sys.exit(0)
    
    def quit_configurator(self):
        """🚪 Salir del configurador"""
        print("\n👋 Saliendo del configurador...")
        sys.exit(0)

if __name__ == '__main__':
    configurator = SettingsManager()
    configurator.run()
