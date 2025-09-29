#!/usr/bin/env python3
"""
🤖 METADATOS_BOT - Launcher Profesional Multi-Interfaz
========================================================

Sistema avanzado con múltiples interfaces de usuario:
- Menú interactivo profesional
- Drag & Drop inteligente  
- Interfaz gráfica (GUI)
- CLI tradicional

Autor: Alvaro Manzo (https://github.com/Alvaro-Manzo)
Repositorio: https://github.com/Alvaro-Manzo/METADATOS_BOT
Versión: 2.0.0 Pro
"""

import sys
import os
import time
from pathlib import Path

# Añadir directorio actual al path para imports
sys.path.insert(0, str(Path(__file__).parent))

def clear_screen():
    """🧹 Limpia la pantalla de forma multiplataforma"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_main_banner():
    """🎨 Banner principal profesional animado"""
    clear_screen()
    
    banner = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                          🤖 METADATOS_BOT v2.0.0 PRO                       ║
║                        Sistema Multi-Interfaz Avanzado                      ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  📸 Imágenes │ 🎵 Audio │ 🎥 Video │ 📄 PDFs │ 📊 Office │ 🌍 GPS │ 🔒 Seguro ║
║                                                                              ║
║  👨‍💻 Desarrollado por: Alvaro Manzo                                          ║  
║  🔗 GitHub: https://github.com/Alvaro-Manzo/METADATOS_BOT                  ║
║  🆕 NUEVO: ¡3 formas diferentes de usar el bot!                            ║
╚══════════════════════════════════════════════════════════════════════════════╝
    """
    
    print(banner)
    print("⚡ Cargando sistema avanzado...", end="", flush=True)
    for i in range(3):
        time.sleep(0.3)
        print(".", end="", flush=True)
    print(" ✅ ¡Listo!\n")

def show_interface_menu():
    """🎯 Menú principal de selección de interfaz"""
    print_main_banner()
    
    menu = """
╔════════════════════════════════════════════════════════════════════════════════╗
║                         🎛️  SELECCIONA TU INTERFAZ FAVORITA                   ║
╠════════════════════════════════════════════════════════════════════════════════╣
║                                                                                ║
║  🎮 1️⃣  MENÚ INTERACTIVO                                                      ║
║      └─ Fácil y guiado paso a paso (RECOMENDADO para principiantes)          ║
║                                                                                ║
║  🖱️  2️⃣  DRAG & DROP                                                          ║
║      └─ Arrastra archivos directamente (Súper rápido)                        ║
║                                                                                ║
║  🖥️  3️⃣  INTERFAZ GRÁFICA (GUI)                                               ║
║      └─ Ventanas y botones como programas normales                           ║
║                                                                                ║
║  💻 4️⃣  MODO TERMINAL AVANZADO                                                ║
║      └─ Para usuarios expertos y automatización                              ║
║                                                                                ║
║  ⚙️  5️⃣  CONFIGURACIÓN Y AJUSTES                                             ║
║      └─ Personalizar el comportamiento del bot                               ║
║                                                                                ║
║  📚 6️⃣  AYUDA Y DOCUMENTACIÓN                                                ║
║      └─ Tutoriales, ejemplos y soporte técnico                              ║
║                                                                                ║
║  🚪 0️⃣  SALIR                                                                 ║
║      └─ Cerrar METADATOS_BOT                                                 ║
║                                                                                ║
╚════════════════════════════════════════════════════════════════════════════════╝

💡 Consejo: Si es tu primera vez, elige la opción 1 (Menú Interactivo)
    """
    
    print(menu)
    
    while True:
        try:
            choice = input("👉 Selecciona una opción (0-6): ").strip()
            
            if choice == '1':
                launch_interactive_menu()
            elif choice == '2':
                launch_drag_drop()
            elif choice == '3':
                launch_gui()
            elif choice == '4':
                launch_cli_mode()
            elif choice == '5':
                launch_settings()
            elif choice == '6':
                show_help()
            elif choice == '0':
                print("\n👋 ¡Gracias por usar METADATOS_BOT! Hasta la próxima.\n")
                sys.exit(0)
            else:
                print("❌ Opción inválida. Por favor, elige un número del 0 al 6.")
                time.sleep(1.5)
                show_interface_menu()
                return
                
        except KeyboardInterrupt:
            print("\n\n⏹️  Operación cancelada. ¡Hasta luego!")
            sys.exit(0)
        except Exception as e:
            print(f"\n❌ Error inesperado: {e}")
            time.sleep(2)
            show_interface_menu()
            return

def launch_interactive_menu():
    """🎮 Lanza el menú interactivo avanzado"""
    try:
        from interactive_menu import InteractiveMenu
        menu = InteractiveMenu()
        menu.run()
    except ImportError:
        print("❌ Módulo de menú interactivo no encontrado. Creando...")
        create_interactive_menu()
        launch_interactive_menu()
    except Exception as e:
        print(f"❌ Error lanzando menú interactivo: {e}")
        input("Presiona Enter para volver al menú principal...")
        show_interface_menu()

def launch_drag_drop():
    """🖱️ Lanza el modo drag & drop"""
    try:
        from drag_drop import DragDropInterface  
        interface = DragDropInterface()
        interface.run()
    except ImportError:
        print("❌ Módulo drag & drop no encontrado. Creando...")
        create_drag_drop()
        launch_drag_drop()
    except Exception as e:
        print(f"❌ Error lanzando drag & drop: {e}")
        input("Presiona Enter para volver al menú principal...")
        show_interface_menu()

def launch_gui():
    """🖥️ Lanza la interfaz gráfica"""
    try:
        import tkinter
        from gui_interface import GUIInterface
        app = GUIInterface()
        app.run()
    except ImportError as e:
        if 'tkinter' in str(e):
            print("❌ Tkinter no está disponible en tu sistema.")
            print("💡 Solución: Instala tkinter o usa otra interfaz.")
        else:
            print("❌ Módulo GUI no encontrado. Creando...")
            create_gui_interface()
            launch_gui()
    except Exception as e:
        print(f"❌ Error lanzando GUI: {e}")
        input("Presiona Enter para volver al menú principal...")
        show_interface_menu()

def launch_cli_mode():
    """💻 Lanza el modo CLI tradicional"""
    clear_screen()
    print("🚀 Lanzando modo CLI avanzado...\n")
    try:
        from main import main
        # Mostrar ayuda por defecto en modo CLI
        sys.argv = ['main.py', '--help']
        main()
    except Exception as e:
        print(f"❌ Error en modo CLI: {e}")
    
    input("\nPresiona Enter para volver al menú principal...")
    show_interface_menu()

def launch_settings():
    """⚙️ Lanza configuración y ajustes"""
    try:
        from settings import SettingsManager
        settings = SettingsManager()
        settings.run()
    except ImportError:
        print("❌ Módulo de configuración no encontrado. Creando...")
        create_settings()
        launch_settings()
    except Exception as e:
        print(f"❌ Error en configuración: {e}")
        input("Presiona Enter para volver al menú principal...")
        show_interface_menu()

def show_help():
    """📚 Muestra ayuda completa"""
    clear_screen()
    help_text = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                            📚 AYUDA Y DOCUMENTACIÓN                         ║
╚══════════════════════════════════════════════════════════════════════════════╝

🎯 ¿QUÉ ES METADATOS_BOT?
   Un extractor profesional que encuentra información oculta en tus archivos.

🔍 TIPOS DE ARCHIVOS SOPORTADOS:
   📸 Imágenes: JPG, PNG, TIFF, HEIC (EXIF, GPS, cámara)
   🎵 Audio: MP3, WAV, FLAC (artista, álbum, duración)  
   🎥 Video: MP4, MOV, AVI (codec, duración, calidad)
   📄 PDFs: Metadatos del documento (autor, fechas)
   📊 Office: Word, Excel, PowerPoint (propiedades)

🎮 ¿CUÁL INTERFAZ ELEGIR?

   🟢 PRINCIPIANTES → Menú Interactivo (Opción 1)
      • Súper fácil, paso a paso
      • No necesitas recordar comandos
      • Perfecto para uso ocasional

   🟡 USUARIOS FRECUENTES → Drag & Drop (Opción 2)  
      • Rapidísimo para archivos individuales
      • Arrastra y listo
      • Ideal para uso diario

   🟠 USUARIOS VISUALES → GUI (Opción 3)
      • Botones y ventanas familiares
      • Como cualquier programa normal
      • Perfecto si prefieres interfaces gráficas

   🔴 EXPERTOS → CLI (Opción 4)
      • Máximo control y automatización
      • Para scripts y uso avanzado
      • Integración con otros programas

🆘 SOLUCIÓN DE PROBLEMAS:
   • Archivo no encontrado → Verifica la ruta
   • Sin metadatos → El archivo puede no tenerlos
   • Error de permisos → Ejecuta como administrador
   • Biblioteca faltante → Reinstala requirements.txt

🔗 ENLACES ÚTILES:
   📖 Documentación: https://github.com/Alvaro-Manzo/METADATOS_BOT
   🐛 Reportar bugs: https://github.com/Alvaro-Manzo/METADATOS_BOT/issues
   💬 Soporte: https://github.com/Alvaro-Manzo/METADATOS_BOT/discussions

    """
    print(help_text)
    input("📖 Presiona Enter para volver al menú principal...")
    show_interface_menu()

def create_interactive_menu():
    """🏗️ Crea el módulo de menú interactivo"""
    print("🔧 Creando interfaz de menú interactivo...")
    # Esta función será implementada después
    pass

def create_drag_drop():
    """🏗️ Crea el módulo drag & drop"""
    print("🔧 Creando interfaz drag & drop...")
    # Esta función será implementada después  
    pass

def create_gui_interface():
    """🏗️ Crea el módulo GUI"""
    print("🔧 Creando interfaz gráfica...")
    # Esta función será implementada después
    pass

def create_settings():
    """🏗️ Crea el módulo de configuración"""
    print("🔧 Creando sistema de configuración...")
    # Esta función será implementada después
    pass

def check_drag_drop_args():
    """🎯 Verifica si se pasaron archivos por drag & drop"""
    if len(sys.argv) > 1:
        # Si hay argumentos, es probablemente drag & drop
        file_path = sys.argv[1]
        if os.path.exists(file_path) and not file_path.startswith('-'):
            return file_path
    return None

def main():
    """🚀 Función principal del launcher"""
    try:
        # Verificar si es drag & drop directo
        dropped_file = check_drag_drop_args()
        if dropped_file:
            print("🎯 Archivo detectado por drag & drop!")
            launch_drag_drop()
            return
        
        # Mostrar menú principal
        show_interface_menu()
        
    except KeyboardInterrupt:
        print("\n\n👋 ¡Hasta luego!")
        sys.exit(0)
    except Exception as e:
        print(f"\n💥 Error crítico: {e}")
        print("🔧 Por favor, reporta este error en: https://github.com/Alvaro-Manzo/METADATOS_BOT/issues")
        sys.exit(1)

if __name__ == '__main__':
    main()
