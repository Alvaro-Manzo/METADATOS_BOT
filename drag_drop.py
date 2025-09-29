#!/usr/bin/env python3
"""
🖱️ Interfaz Drag & Drop Profesional - METADATOS_BOT
===================================================

Interfaz súper rápida: simplemente arrastra archivos y analízalos.
Perfecto para uso diario y análisis rápidos.

Autor: Alvaro Manzo
Versión: 2.0.0 Pro
"""

import os
import sys
import time
import json
from pathlib import Path
from typing import List, Optional

# Importar el extractor principal
try:
    from main import MetadataExtractor, format_output
except ImportError:
    print("❌ Error: No se pudo importar el extractor principal.")
    sys.exit(1)

class DragDropInterface:
    """🖱️ Interfaz principal Drag & Drop"""
    
    def __init__(self):
        self.extractor = MetadataExtractor(verbose=False)
        self.processed_files = []
        self.settings = self.load_settings()
    
    def clear_screen(self):
        """🧹 Limpia la pantalla"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self):
        """🎨 Header de la interfaz Drag & Drop"""
        self.clear_screen()
        header = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                       🖱️  INTERFAZ DRAG & DROP PRO                          ║
║                         METADATOS_BOT v2.0.0 Pro                           ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Súper rápido • Arrastra archivos • Sin complicaciones • Para uso diario   ║
╚══════════════════════════════════════════════════════════════════════════════╝
        """
        print(header)
    
    def run(self):
        """🚀 Ejecuta la interfaz principal"""
        # Verificar si hay archivos pasados como argumentos (drag & drop)
        if len(sys.argv) > 1:
            self.process_dropped_files(sys.argv[1:])
        else:
            self.show_drag_drop_interface()
    
    def show_drag_drop_interface(self):
        """🎯 Muestra la interfaz principal de drag & drop"""
        while True:
            self.print_header()
            
            interface = """
🎯 FORMAS DE USAR DRAG & DROP:

┌─────────────────────────────────────────────────────────────────────────────┐
│                            🖱️  MÉTODOS DRAG & DROP                         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  🎯 MÉTODO 1: DESDE TERMINAL                                               │
│     python drag_drop.py archivo1.jpg archivo2.pdf archivo3.mp3            │
│                                                                             │
│  🎯 MÉTODO 2: ARRASTRA AL PROGRAMA                                          │
│     • Arrastra archivos directamente al icono de drag_drop.py             │
│     • O al acceso directo que crearemos                                    │
│                                                                             │
│  🎯 MÉTODO 3: DESDE EXPLORADOR                                             │
│     • Abre el explorador de archivos integrado                            │
│     • Selecciona múltiples archivos                                       │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                              🔧 OPCIONES RÁPIDAS                           │
├─────────────────────────────────────────────────────────────────────────────┤
│  1️⃣  📂 Seleccionar archivos manualmente                                  │
│  2️⃣  📁 Analizar toda una carpeta                                         │
│  3️⃣  🔍 Buscar archivos por tipo                                          │
│  4️⃣  📊 Ver archivos procesados recientemente                             │
│  5️⃣  ⚙️ Configuración rápida                                              │
│  6️⃣  🎮 Cambiar a menú interactivo                                        │
│  7️⃣  🖥️ Cambiar a interfaz gráfica                                        │
│  ❌ Q  🚪 Salir                                                            │
└─────────────────────────────────────────────────────────────────────────────┘

💡 TIP PRO: Arrastra varios archivos juntos para análisis en lote
            """
            
            print(interface)
            self.show_quick_stats()
            
            choice = input("\n👉 Elige una opción: ").strip().lower()
            
            if choice == '1':
                self.select_files_manually()
            elif choice == '2':
                self.analyze_folder()
            elif choice == '3':
                self.search_files_by_type()
            elif choice == '4':
                self.show_recent_files()
            elif choice == '5':
                self.quick_settings()
            elif choice == '6':
                self.switch_to_interactive()
            elif choice == '7':
                self.switch_to_gui()
            elif choice == 'q':
                self.exit_program()
            else:
                print("❌ Opción inválida")
                time.sleep(1)
    
    def show_quick_stats(self):
        """📊 Muestra estadísticas rápidas"""
        total_processed = len(self.processed_files)
        
        print(f"""
📊 Estadísticas de sesión:
   🔍 Archivos procesados: {total_processed}
   ⚙️ Formato de salida: {self.settings.get('format', 'table').upper()}
   💾 Auto-guardar: {'✅' if self.settings.get('auto_save', False) else '❌'}
        """)
    
    def process_dropped_files(self, file_paths: List[str]):
        """🎯 Procesa archivos arrastrados"""
        self.print_header()
        print("🎯 PROCESANDO ARCHIVOS ARRASTRADOS")
        print("=" * 50)
        
        valid_files = []
        
        # Filtrar archivos válidos
        for file_path in file_paths:
            if os.path.exists(file_path) and os.path.isfile(file_path):
                valid_files.append(file_path)
            else:
                print(f"⚠️  Saltando: {file_path} (no encontrado)")
        
        if not valid_files:
            print("❌ No se encontraron archivos válidos")
            input("Presiona Enter para continuar...")
            return
        
        print(f"\n📁 Archivos válidos encontrados: {len(valid_files)}")
        
        # Mostrar lista de archivos
        for i, file_path in enumerate(valid_files, 1):
            file_size = self.get_file_size(file_path)
            print(f"   {i:2d}. 📄 {Path(file_path).name} ({file_size})")
        
        # Confirmar procesamiento
        if len(valid_files) > 1:
            confirm = input(f"\n🚀 ¿Procesar {len(valid_files)} archivos? (s/n): ").strip().lower()
            if confirm not in ['s', 'sí', 'si', 'y', 'yes', '']:
                return
        
        # Procesar archivos
        self.batch_process_files(valid_files)
    
    def batch_process_files(self, file_paths: List[str]):
        """⚡ Procesamiento en lote de archivos"""
        results = []
        total_files = len(file_paths)
        
        print(f"\n⚡ PROCESANDO {total_files} ARCHIVO(S)...")
        print("─" * 60)
        
        for i, file_path in enumerate(file_paths, 1):
            try:
                print(f"\n📂 [{i}/{total_files}] Procesando: {Path(file_path).name}")
                
                # Mostrar progreso
                progress = "█" * (i * 20 // total_files)
                remaining = "░" * (20 - len(progress))
                percentage = (i * 100) // total_files
                print(f"   🔄 [{progress}{remaining}] {percentage}%")
                
                # Extraer metadatos
                result = self.extractor.extract_metadata(file_path)
                results.append(result)
                self.processed_files.append({
                    'path': file_path,
                    'timestamp': time.time(),
                    'result': result
                })
                
                # Mostrar resumen rápido
                metadata_count = len([k for k in result.get('metadata', {}).keys() if not k.startswith('error')])
                has_geo = len(result.get('geo', {})) > 0
                
                print(f"   ✅ Metadatos: {metadata_count} | GPS: {'Sí' if has_geo else 'No'}")
                
            except Exception as e:
                print(f"   ❌ Error: {e}")
                results.append({'error': str(e), 'file': Path(file_path).name})
        
        # Mostrar resultados
        self.show_batch_results(results)
    
    def show_batch_results(self, results: List[dict]):
        """📊 Muestra resultados del procesamiento en lote"""
        print(f"\n📊 RESULTADOS DEL PROCESAMIENTO")
        print("═" * 60)
        
        successful = len([r for r in results if 'error' not in r])
        failed = len(results) - successful
        
        print(f"✅ Procesados exitosamente: {successful}")
        print(f"❌ Errores: {failed}")
        
        # Opciones post-procesamiento
        print(f"\n🎯 ¿QUÉ HACER CON LOS RESULTADOS?")
        print("─" * 40)
        print("   1️⃣  👀 Ver todos los resultados")
        print("   2️⃣  💾 Guardar en archivos separados")
        print("   3️⃣  📄 Guardar reporte consolidado")
        print("   4️⃣  📊 Mostrar solo estadísticas")
        print("   5️⃣  🔙 Volver al menú")
        
        choice = input("\n👉 Elige opción (1-5): ").strip()
        
        if choice == '1':
            self.show_all_results(results)
        elif choice == '2':
            self.save_individual_results(results)
        elif choice == '3':
            self.save_consolidated_report(results)
        elif choice == '4':
            self.show_statistics(results)
        elif choice == '5':
            return
        else:
            print("❌ Opción inválida")
            time.sleep(1)
    
    def show_all_results(self, results: List[dict]):
        """👀 Muestra todos los resultados individualmente"""
        for i, result in enumerate(results, 1):
            self.clear_screen()
            print(f"📄 RESULTADO {i} DE {len(results)}")
            print("─" * 50)
            
            if 'error' in result:
                print(f"❌ Error procesando: {result.get('file', 'Desconocido')}")
                print(f"💥 Error: {result['error']}")
            else:
                formatted_output = format_output(result, self.settings.get('format', 'table'))
                print(formatted_output)
            
            if i < len(results):
                input(f"\n➡️  Presiona Enter para ver el siguiente ({i+1}/{len(results)})...")
        
        input("\n✅ Presiona Enter para continuar...")
    
    def save_individual_results(self, results: List[dict]):
        """💾 Guarda resultados en archivos separados"""
        print(f"\n💾 GUARDANDO RESULTADOS INDIVIDUALES")
        print("─" * 50)
        
        save_dir = Path(self.settings.get('save_location', Path.home() / 'Desktop'))
        timestamp = int(time.time())
        
        saved_count = 0
        
        for i, result in enumerate(results, 1):
            try:
                if 'error' not in result:
                    filename = f"{result.get('file', f'archivo_{i}')}_{timestamp}.json"
                    # Limpiar nombre de archivo
                    filename = self.clean_filename(filename)
                    
                    filepath = save_dir / filename
                    
                    with open(filepath, 'w', encoding='utf-8') as f:
                        json.dump(result, f, indent=2, ensure_ascii=False)
                    
                    print(f"   ✅ {filename}")
                    saved_count += 1
                else:
                    print(f"   ⚠️  Saltando archivo con error: {result.get('file', 'Desconocido')}")
                    
            except Exception as e:
                print(f"   ❌ Error guardando {result.get('file', 'archivo')}: {e}")
        
        print(f"\n📊 Archivos guardados: {saved_count}")
        print(f"📁 Ubicación: {save_dir}")
        
        input("\nPresiona Enter para continuar...")
    
    def save_consolidated_report(self, results: List[dict]):
        """📄 Guarda reporte consolidado"""
        print(f"\n📄 CREANDO REPORTE CONSOLIDADO")
        print("─" * 50)
        
        timestamp = int(time.time())
        report_name = f"reporte_metadatos_{timestamp}.json"
        
        save_dir = Path(self.settings.get('save_location', Path.home() / 'Desktop'))
        filepath = save_dir / report_name
        
        # Crear reporte completo
        report = {
            'timestamp': timestamp,
            'total_files': len(results),
            'successful': len([r for r in results if 'error' not in r]),
            'failed': len([r for r in results if 'error' in r]),
            'results': results,
            'summary': self.generate_summary(results)
        }
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(report, f, indent=2, ensure_ascii=False)
            
            print(f"✅ Reporte guardado: {report_name}")
            print(f"📁 Ubicación: {save_dir}")
            print(f"📊 Total de archivos: {len(results)}")
            
        except Exception as e:
            print(f"❌ Error guardando reporte: {e}")
        
        input("\nPresiona Enter para continuar...")
    
    def show_statistics(self, results: List[dict]):
        """📊 Muestra estadísticas detalladas"""
        self.clear_screen()
        print("📊 ESTADÍSTICAS DETALLADAS")
        print("═" * 50)
        
        successful = [r for r in results if 'error' not in r]
        failed = [r for r in results if 'error' in r]
        
        # Estadísticas generales
        print(f"\n📈 Resumen general:")
        print(f"   📄 Total de archivos: {len(results)}")
        print(f"   ✅ Procesados exitosamente: {len(successful)}")
        print(f"   ❌ Errores: {len(failed)}")
        
        if successful:
            # Análisis por tipo de archivo
            types = {}
            for result in successful:
                file_type = result.get('type', 'unknown')
                types[file_type] = types.get(file_type, 0) + 1
            
            print(f"\n🗂️  Tipos de archivo procesados:")
            for file_type, count in sorted(types.items()):
                print(f"   📋 {file_type}: {count}")
            
            # Archivos con GPS
            with_gps = len([r for r in successful if r.get('geo')])
            print(f"\n🌍 Archivos con datos GPS: {with_gps}")
            
            # Tamaños de archivo
            sizes = [r.get('size_bytes', 0) for r in successful if r.get('size_bytes')]
            if sizes:
                total_size = sum(sizes)
                avg_size = total_size / len(sizes)
                print(f"\n📏 Análisis de tamaños:")
                print(f"   📊 Tamaño total: {self.format_size(total_size)}")
                print(f"   📊 Tamaño promedio: {self.format_size(int(avg_size))}")
        
        if failed:
            print(f"\n❌ Archivos con errores:")
            for result in failed:
                print(f"   💥 {result.get('file', 'Desconocido')}: {result.get('error', 'Error desconocido')}")
        
        input("\n📖 Presiona Enter para continuar...")
    
    def select_files_manually(self):
        """📂 Selector manual de archivos"""
        self.print_header()
        print("📂 SELECTOR MANUAL DE ARCHIVOS")
        print("─" * 50)
        
        print("\n💡 Formas de seleccionar:")
        print("   1️⃣  Escribir rutas separadas por comas")
        print("   2️⃣  Usar el explorador integrado")
        print("   3️⃣  Patrones con wildcards (*.jpg, *.pdf)")
        
        choice = input("\n👉 Elige método (1-3): ").strip()
        
        if choice == '1':
            self.input_file_paths()
        elif choice == '2':
            self.integrated_file_explorer()
        elif choice == '3':
            self.wildcard_selection()
        else:
            print("❌ Método inválido")
            time.sleep(1)
    
    def input_file_paths(self):
        """✏️ Entrada manual de rutas"""
        print("\n✏️ ENTRADA MANUAL DE RUTAS")
        print("─" * 40)
        print("💡 Separa múltiples archivos con comas")
        print("📝 Ejemplo: imagen1.jpg, documento.pdf, audio.mp3")
        
        input_text = input("\n📁 Rutas de archivos: ").strip()
        
        if not input_text:
            return
        
        # Parsear rutas
        paths = [path.strip() for path in input_text.split(',')]
        valid_paths = [path for path in paths if os.path.exists(path)]
        
        if valid_paths:
            self.process_dropped_files(valid_paths)
        else:
            print("❌ No se encontraron archivos válidos")
            input("Presiona Enter para continuar...")
    
    def integrated_file_explorer(self):
        """📂 Explorador integrado con selección múltiple"""
        current_dir = Path.cwd()
        selected_files = []
        
        while True:
            self.clear_screen()
            print(f"📂 EXPLORADOR INTEGRADO")
            print(f"📍 {current_dir}")
            print("─" * 60)
            
            # Listar contenido
            items = list(current_dir.iterdir())
            folders = [item for item in items if item.is_dir()][:10]
            files = [item for item in items if item.is_file()][:20]
            
            # Mostrar carpetas
            if folders:
                print("📁 Carpetas:")
                for i, folder in enumerate(folders, 1):
                    print(f"   F{i:2d}. 📁 {folder.name}")
            
            # Mostrar archivos
            if files:
                print("\n📄 Archivos:")
                for i, file in enumerate(files, 1):
                    size = self.get_file_size(str(file))
                    status = "✅" if str(file) in selected_files else "⚪"
                    print(f"   {i:2d}. {status} {file.name} ({size})")
            
            print(f"\n📋 Archivos seleccionados: {len(selected_files)}")
            print("─" * 60)
            print("🔧 Comandos:")
            print("   F1-F10: Entrar a carpeta | 1-20: Seleccionar archivo")
            print("   all: Seleccionar todos | clear: Limpiar selección")
            print("   ..: Carpeta superior | process: Procesar seleccionados")
            print("   quit: Salir")
            
            command = input("\n👉 Comando: ").strip().lower()
            
            if command == 'quit':
                break
            elif command == '..':
                current_dir = current_dir.parent
            elif command == 'all':
                selected_files.extend([str(f) for f in files if str(f) not in selected_files])
            elif command == 'clear':
                selected_files.clear()
            elif command == 'process':
                if selected_files:
                    self.process_dropped_files(selected_files)
                    break
                else:
                    print("❌ No hay archivos seleccionados")
                    time.sleep(1)
            elif command.startswith('f') and command[1:].isdigit():
                idx = int(command[1:]) - 1
                if 0 <= idx < len(folders):
                    current_dir = folders[idx]
            elif command.isdigit():
                idx = int(command) - 1
                if 0 <= idx < len(files):
                    file_path = str(files[idx])
                    if file_path in selected_files:
                        selected_files.remove(file_path)
                    else:
                        selected_files.append(file_path)
            else:
                print("❌ Comando no reconocido")
                time.sleep(1)
    
    def wildcard_selection(self):
        """🎯 Selección con patrones wildcard"""
        print("\n🎯 SELECCIÓN CON PATRONES")
        print("─" * 40)
        print("💡 Ejemplos de patrones:")
        print("   *.jpg        → Todas las imágenes JPG")
        print("   *.pdf        → Todos los PDFs") 
        print("   imagen_*.png → PNGs que empiecen con 'imagen_'")
        print("   **/*.mp3     → MP3s en subcarpetas también")
        
        pattern = input("\n🔍 Patrón de búsqueda: ").strip()
        
        if not pattern:
            return
        
        try:
            if '**/' in pattern:
                # Búsqueda recursiva
                files = list(Path('.').rglob(pattern.replace('**/', '')))
            else:
                # Búsqueda en directorio actual
                files = list(Path('.').glob(pattern))
            
            if files:
                file_paths = [str(f) for f in files if f.is_file()]
                print(f"\n✅ Encontrados {len(file_paths)} archivos:")
                for f in file_paths[:10]:  # Mostrar primeros 10
                    print(f"   📄 {Path(f).name}")
                
                if len(file_paths) > 10:
                    print(f"   ... y {len(file_paths) - 10} más")
                
                confirm = input(f"\n🚀 ¿Procesar {len(file_paths)} archivos? (s/n): ").strip().lower()
                if confirm in ['s', 'sí', 'si', 'y', 'yes']:
                    self.process_dropped_files(file_paths)
            else:
                print("❌ No se encontraron archivos con ese patrón")
                input("Presiona Enter para continuar...")
                
        except Exception as e:
            print(f"❌ Error en la búsqueda: {e}")
            input("Presiona Enter para continuar...")
    
    def analyze_folder(self):
        """📁 Analiza toda una carpeta"""
        print("\n📁 ANALIZADOR DE CARPETA COMPLETA")
        print("─" * 50)
        
        folder_path = input("📂 Ruta de la carpeta: ").strip() or '.'
        
        if not os.path.isdir(folder_path):
            print(f"❌ Carpeta no encontrada: {folder_path}")
            input("Presiona Enter para continuar...")
            return
        
        # Contar archivos
        folder = Path(folder_path)
        all_files = [f for f in folder.rglob('*') if f.is_file()]
        
        print(f"\n📊 Carpeta: {folder.absolute()}")
        print(f"📄 Total de archivos: {len(all_files)}")
        
        if len(all_files) > 50:
            print(f"⚠️  ¡Son muchos archivos! Esto puede tomar tiempo.")
            confirm = input("¿Continuar de todas formas? (s/n): ").strip().lower()
            if confirm not in ['s', 'sí', 'si', 'y', 'yes']:
                return
        
        file_paths = [str(f) for f in all_files]
        self.process_dropped_files(file_paths)
    
    def search_files_by_type(self):
        """🔍 Búsqueda por tipo de archivo"""
        self.clear_screen()
        print("🔍 BÚSQUEDA POR TIPO DE ARCHIVO")
        print("─" * 50)
        
        types = {
            '1': ('📸 Imágenes', ['*.jpg', '*.jpeg', '*.png', '*.tiff', '*.bmp', '*.gif']),
            '2': ('🎵 Audio', ['*.mp3', '*.wav', '*.flac', '*.aac', '*.ogg']),
            '3': ('🎥 Video', ['*.mp4', '*.mov', '*.avi', '*.mkv', '*.wmv']),
            '4': ('📄 PDFs', ['*.pdf']),
            '5': ('📊 Office', ['*.docx', '*.xlsx', '*.pptx', '*.doc', '*.xls']),
            '6': ('🤖 Todos los soportados', ['*.jpg', '*.jpeg', '*.png', '*.mp3', '*.wav', '*.pdf', '*.docx', '*.xlsx'])
        }
        
        print("🎯 Tipos disponibles:")
        for key, (name, _) in types.items():
            print(f"   {key}️⃣  {name}")
        
        choice = input("\n👉 Elige tipo (1-6): ").strip()
        
        if choice in types:
            name, patterns = types[choice]
            print(f"\n🔍 Buscando {name.lower()}...")
            
            found_files = []
            for pattern in patterns:
                found_files.extend(Path('.').rglob(pattern))
            
            file_paths = [str(f) for f in found_files if f.is_file()]
            
            if file_paths:
                print(f"✅ Encontrados {len(file_paths)} archivos")
                self.process_dropped_files(file_paths)
            else:
                print(f"❌ No se encontraron archivos de tipo {name.lower()}")
                input("Presiona Enter para continuar...")
        else:
            print("❌ Tipo inválido")
            time.sleep(1)
    
    def show_recent_files(self):
        """📊 Muestra archivos procesados recientemente"""
        if not self.processed_files:
            print("\n❌ No hay archivos procesados en esta sesión")
            input("Presiona Enter para continuar...")
            return
        
        self.clear_screen()
        print("📊 ARCHIVOS PROCESADOS RECIENTEMENTE")
        print("─" * 60)
        
        # Ordenar por timestamp
        recent = sorted(self.processed_files, key=lambda x: x['timestamp'], reverse=True)
        
        for i, item in enumerate(recent[:20], 1):  # Últimos 20
            path = Path(item['path'])
            timestamp = time.ctime(item['timestamp'])
            result = item['result']
            
            metadata_count = len([k for k in result.get('metadata', {}).keys() if not k.startswith('error')])
            has_gps = len(result.get('geo', {})) > 0
            
            print(f"{i:2d}. 📄 {path.name}")
            print(f"    📅 {timestamp}")
            print(f"    📊 Metadatos: {metadata_count} | GPS: {'Sí' if has_gps else 'No'}")
            print()
        
        input("📖 Presiona Enter para continuar...")
    
    def quick_settings(self):
        """⚙️ Configuración rápida"""
        while True:
            self.clear_screen()
            print("⚙️ CONFIGURACIÓN RÁPIDA")
            print("─" * 30)
            
            print(f"\n📋 Configuración actual:")
            print(f"   1️⃣  📊 Formato: {self.settings.get('format', 'table').upper()}")
            print(f"   2️⃣  💾 Auto-guardar: {'✅' if self.settings.get('auto_save', False) else '❌'}")
            print(f"   3️⃣  📁 Carpeta: {self.settings.get('save_location', 'Desktop')}")
            
            print(f"\n🔧 Cambiar:")
            print("   1-3. Modificar configuración")
            print("   S. 💾 Guardar cambios")
            print("   B. 🔙 Volver")
            
            choice = input("\n👉 Opción: ").strip().lower()
            
            if choice == '1':
                self.change_format()
            elif choice == '2':
                self.settings['auto_save'] = not self.settings.get('auto_save', False)
            elif choice == '3':
                self.change_save_location()
            elif choice == 's':
                self.save_settings()
                print("✅ Configuración guardada!")
                time.sleep(1)
            elif choice == 'b':
                break
            else:
                print("❌ Opción inválida")
                time.sleep(1)
    
    def change_format(self):
        """📊 Cambia formato de salida"""
        formats = {'1': 'table', '2': 'json', '3': 'csv'}
        
        print("\n📊 Formatos disponibles:")
        print("   1️⃣  Tabla (fácil de leer)")
        print("   2️⃣  JSON (para programas)")
        print("   3️⃣  CSV (para Excel)")
        
        choice = input("👉 Elige (1-3): ").strip()
        
        if choice in formats:
            self.settings['format'] = formats[choice]
            print(f"✅ Formato cambiado a {formats[choice].upper()}")
        else:
            print("❌ Formato inválido")
        
        time.sleep(1)
    
    def change_save_location(self):
        """📁 Cambia ubicación de guardado"""
        locations = {
            '1': str(Path.home()),
            '2': str(Path.home() / 'Desktop'),
            '3': str(Path.home() / 'Documents'),
        }
        
        print("\n📁 Ubicaciones:")
        print("   1️⃣  🏠 Carpeta personal")
        print("   2️⃣  📱 Escritorio")
        print("   3️⃣  📄 Documentos")
        print("   4️⃣  ✏️  Personalizada")
        
        choice = input("👉 Elige (1-4): ").strip()
        
        if choice in locations:
            self.settings['save_location'] = locations[choice]
        elif choice == '4':
            custom = input("📁 Ruta personalizada: ").strip()
            if os.path.exists(custom):
                self.settings['save_location'] = custom
            else:
                print("❌ Ruta inválida")
        else:
            print("❌ Opción inválida")
        
        time.sleep(1)
    
    # Métodos auxiliares
    
    def get_file_size(self, file_path: str) -> str:
        """📏 Obtiene tamaño formateado del archivo"""
        try:
            size = os.path.getsize(file_path)
            return self.format_size(size)
        except:
            return "N/A"
    
    def format_size(self, size_bytes: int) -> str:
        """📏 Formatea bytes a unidades legibles"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.1f} TB"
    
    def clean_filename(self, filename: str) -> str:
        """🧹 Limpia nombre de archivo para guardado"""
        import re
        # Remover caracteres no válidos
        filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
        return filename
    
    def generate_summary(self, results: List[dict]) -> dict:
        """📊 Genera resumen de resultados"""
        successful = [r for r in results if 'error' not in r]
        
        types = {}
        for result in successful:
            file_type = result.get('type', 'unknown')
            types[file_type] = types.get(file_type, 0) + 1
        
        return {
            'total': len(results),
            'successful': len(successful),
            'failed': len(results) - len(successful),
            'types': types,
            'with_gps': len([r for r in successful if r.get('geo')])
        }
    
    def load_settings(self) -> dict:
        """📥 Carga configuración"""
        default_settings = {
            'format': 'table',
            'auto_save': False,
            'save_location': str(Path.home() / 'Desktop')
        }
        
        try:
            settings_file = Path.home() / '.metadatos_bot_dragdrop.json'
            if settings_file.exists():
                with open(settings_file, 'r') as f:
                    saved = json.load(f)
                    default_settings.update(saved)
        except:
            pass
        
        return default_settings
    
    def save_settings(self):
        """💾 Guarda configuración"""
        try:
            settings_file = Path.home() / '.metadatos_bot_dragdrop.json'
            with open(settings_file, 'w') as f:
                json.dump(self.settings, f, indent=2)
        except Exception as e:
            print(f"⚠️  Error guardando: {e}")
    
    def switch_to_interactive(self):
        """🎮 Cambia a menú interactivo"""
        print("\n🎮 Cambiando a menú interactivo...")
        try:
            from launcher import show_interface_menu
            show_interface_menu()
        except:
            print("❌ Error cambiando de interfaz")
            time.sleep(1)
    
    def switch_to_gui(self):
        """🖥️ Cambia a interfaz gráfica"""
        print("\n🖥️ Cambiando a interfaz gráfica...")
        try:
            from launcher import launch_gui
            launch_gui()
        except:
            print("❌ Error cambiando de interfaz")
            time.sleep(1)
    
    def exit_program(self):
        """🚪 Sale del programa"""
        print("\n👋 ¡Gracias por usar Drag & Drop de METADATOS_BOT!")
        sys.exit(0)

if __name__ == '__main__':
    interface = DragDropInterface()
    interface.run()
