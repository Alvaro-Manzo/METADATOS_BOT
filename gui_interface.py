#!/usr/bin/env python3
"""
🖥️ Interfaz Gráfica Profesional - METADATOS_BOT
==============================================

Interfaz con ventanas y botones familiar para usuarios que prefieren
interfaces gráficas tradicionales.

Autor: Alvaro Manzo
Versión: 2.0.0 Pro
"""

import sys
import os
import json
import time
import threading
from pathlib import Path
from tkinter import *
from tkinter import ttk, filedialog, messagebox, scrolledtext
from typing import Optional, List, Dict, Any

# Importar el extractor principal
try:
    from main import MetadataExtractor, format_output
except ImportError:
    print("❌ Error: No se pudo importar el extractor principal.")
    sys.exit(1)

class GUIInterface:
    """🖥️ Interfaz gráfica principal"""
    
    def __init__(self):
        self.root = Tk()
        self.extractor = MetadataExtractor(verbose=False)
        self.current_results = None
        self.processing = False
        
        self.setup_window()
        self.create_widgets()
        self.setup_styles()
        self.load_settings()
    
    def setup_window(self):
        """🪟 Configura la ventana principal"""
        self.root.title("🤖 METADATOS_BOT v2.0.0 Pro - Interfaz Gráfica")
        self.root.geometry("1000x700")
        self.root.minsize(800, 600)
        
        # Configurar icono y estilo
        try:
            self.root.iconbitmap("icon.ico")  # Si existe
        except:
            pass
        
        # Centrar ventana
        self.center_window()
        
        # Configurar protocolo de cierre
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def center_window(self):
        """🎯 Centra la ventana en pantalla"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")
    
    def setup_styles(self):
        """🎨 Configura estilos visuales"""
        style = ttk.Style()
        
        # Configurar tema
        try:
            style.theme_use('clam')  # Tema moderno
        except:
            pass
        
        # Colores personalizados
        style.configure('Title.TLabel', font=('Arial', 16, 'bold'))
        style.configure('Header.TLabel', font=('Arial', 12, 'bold'))
        style.configure('Success.TLabel', foreground='green')
        style.configure('Error.TLabel', foreground='red')
        style.configure('Warning.TLabel', foreground='orange')
    
    def create_widgets(self):
        """🏗️ Crea todos los widgets de la interfaz"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(W, E, N, S))
        
        # Configurar grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(4, weight=1)
        
        # Título principal
        title_label = ttk.Label(main_frame, text="🤖 METADATOS_BOT Pro", style='Title.TLabel')
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Frame de selección de archivos
        self.create_file_selection_frame(main_frame)
        
        # Frame de opciones
        self.create_options_frame(main_frame)
        
        # Frame de acciones
        self.create_actions_frame(main_frame)
        
        # Frame de resultados
        self.create_results_frame(main_frame)
        
        # Barra de estado
        self.create_status_bar(main_frame)
    
    def create_file_selection_frame(self, parent):
        """📁 Frame para selección de archivos"""
        # Frame principal
        file_frame = ttk.LabelFrame(parent, text="📁 Selección de Archivos", padding="10")
        file_frame.grid(row=1, column=0, columnspan=3, sticky=(W, E), pady=(0, 10))
        file_frame.columnconfigure(1, weight=1)
        
        # Variable para archivo seleccionado
        self.selected_file_var = StringVar()
        
        # Label y entry para archivo
        ttk.Label(file_frame, text="Archivo:").grid(row=0, column=0, sticky=W, padx=(0, 5))
        
        self.file_entry = ttk.Entry(file_frame, textvariable=self.selected_file_var, width=60)
        self.file_entry.grid(row=0, column=1, sticky=(W, E), padx=(0, 5))
        
        # Botones de selección
        ttk.Button(file_frame, text="📂 Buscar", command=self.select_file).grid(row=0, column=2, padx=(0, 5))
        ttk.Button(file_frame, text="📁 Múltiples", command=self.select_multiple_files).grid(row=0, column=3, padx=(0, 5))
        ttk.Button(file_frame, text="🌐 URL", command=self.select_url).grid(row=0, column=4)
        
        # Lista de archivos seleccionados (para modo múltiple)
        self.files_listbox = Listbox(file_frame, height=4)
        self.files_listbox.grid(row=1, column=0, columnspan=5, sticky=(W, E), pady=(10, 0))
        
        # Scrollbar para listbox
        scrollbar = ttk.Scrollbar(file_frame, orient=VERTICAL, command=self.files_listbox.yview)
        scrollbar.grid(row=1, column=5, sticky=(N, S))
        self.files_listbox.config(yscrollcommand=scrollbar.set)
        
        # Botón para limpiar lista
        ttk.Button(file_frame, text="🗑️ Limpiar Lista", command=self.clear_file_list).grid(row=2, column=0, columnspan=3, pady=(5, 0), sticky=W)
    
    def create_options_frame(self, parent):
        """⚙️ Frame para opciones de configuración"""
        options_frame = ttk.LabelFrame(parent, text="⚙️ Opciones de Análisis", padding="10")
        options_frame.grid(row=2, column=0, columnspan=3, sticky=(W, E), pady=(0, 10))
        
        # Variables de opciones
        self.format_var = StringVar(value="table")
        self.verbose_var = BooleanVar(value=False)
        self.auto_save_var = BooleanVar(value=False)
        self.save_location_var = StringVar(value=str(Path.home() / 'Desktop'))
        
        # Formato de salida
        ttk.Label(options_frame, text="📊 Formato de salida:").grid(row=0, column=0, sticky=W, padx=(0, 10))
        
        format_frame = ttk.Frame(options_frame)
        format_frame.grid(row=0, column=1, sticky=W)
        
        ttk.Radiobutton(format_frame, text="📋 Tabla", variable=self.format_var, value="table").pack(side=LEFT, padx=(0, 10))
        ttk.Radiobutton(format_frame, text="📄 JSON", variable=self.format_var, value="json").pack(side=LEFT, padx=(0, 10))
        ttk.Radiobutton(format_frame, text="📊 CSV", variable=self.format_var, value="csv").pack(side=LEFT)
        
        # Opciones adicionales
        ttk.Checkbutton(options_frame, text="🔍 Modo detallado", variable=self.verbose_var).grid(row=1, column=0, sticky=W, pady=(10, 0))
        ttk.Checkbutton(options_frame, text="💾 Guardar automáticamente", variable=self.auto_save_var).grid(row=1, column=1, sticky=W, pady=(10, 0))
        
        # Ubicación de guardado
        ttk.Label(options_frame, text="📁 Guardar en:").grid(row=2, column=0, sticky=W, pady=(10, 0))
        
        save_frame = ttk.Frame(options_frame)
        save_frame.grid(row=2, column=1, sticky=(W, E), pady=(10, 0))
        save_frame.columnconfigure(0, weight=1)
        
        self.save_entry = ttk.Entry(save_frame, textvariable=self.save_location_var, width=40)
        self.save_entry.grid(row=0, column=0, sticky=(W, E), padx=(0, 5))
        
        ttk.Button(save_frame, text="📂", command=self.select_save_location).grid(row=0, column=1)
    
    def create_actions_frame(self, parent):
        """🚀 Frame para botones de acción"""
        actions_frame = ttk.Frame(parent)
        actions_frame.grid(row=3, column=0, columnspan=3, pady=(0, 10))
        
        # Botones principales
        self.analyze_btn = ttk.Button(actions_frame, text="🔍 Analizar", command=self.start_analysis, style='Accent.TButton')
        self.analyze_btn.pack(side=LEFT, padx=(0, 10))
        
        ttk.Button(actions_frame, text="💾 Guardar Resultados", command=self.save_results).pack(side=LEFT, padx=(0, 10))
        ttk.Button(actions_frame, text="📋 Copiar", command=self.copy_results).pack(side=LEFT, padx=(0, 10))
        ttk.Button(actions_frame, text="🔄 Limpiar", command=self.clear_results).pack(side=LEFT, padx=(0, 10))
        
        # Barra de progreso
        self.progress_var = DoubleVar()
        self.progress_bar = ttk.Progressbar(actions_frame, variable=self.progress_var, mode='determinate')
        self.progress_bar.pack(side=RIGHT, padx=(10, 0), fill=X, expand=True)
    
    def create_results_frame(self, parent):
        """📊 Frame para mostrar resultados"""
        results_frame = ttk.LabelFrame(parent, text="📊 Resultados del Análisis", padding="10")
        results_frame.grid(row=4, column=0, columnspan=3, sticky=(W, E, N, S), pady=(0, 10))
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        
        # Notebook para pestañas
        self.notebook = ttk.Notebook(results_frame)
        self.notebook.grid(row=0, column=0, sticky=(W, E, N, S))
        
        # Pestaña de resultados formateados
        self.formatted_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.formatted_frame, text="📋 Resultados")
        
        self.results_text = scrolledtext.ScrolledText(self.formatted_frame, wrap=WORD, width=80, height=20)
        self.results_text.pack(fill=BOTH, expand=True)
        
        # Pestaña de JSON raw
        self.json_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.json_frame, text="📄 JSON Raw")
        
        self.json_text = scrolledtext.ScrolledText(self.json_frame, wrap=WORD, width=80, height=20)
        self.json_text.pack(fill=BOTH, expand=True)
        
        # Pestaña de estadísticas
        self.stats_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.stats_frame, text="📈 Estadísticas")
        
        self.stats_text = scrolledtext.ScrolledText(self.stats_frame, wrap=WORD, width=80, height=20)
        self.stats_text.pack(fill=BOTH, expand=True)
    
    def create_status_bar(self, parent):
        """📊 Barra de estado"""
        status_frame = ttk.Frame(parent)
        status_frame.grid(row=5, column=0, columnspan=3, sticky=(W, E))
        
        self.status_var = StringVar(value="✅ Listo para analizar archivos")
        self.status_label = ttk.Label(status_frame, textvariable=self.status_var)
        self.status_label.pack(side=LEFT)
        
        # Información adicional
        self.info_var = StringVar(value="🤖 METADATOS_BOT v2.0.0 Pro")
        ttk.Label(status_frame, textvariable=self.info_var).pack(side=RIGHT)
    
    def select_file(self):
        """📂 Selecciona un archivo individual"""
        filetypes = [
            ("Todos los soportados", "*.jpg;*.jpeg;*.png;*.tiff;*.mp3;*.wav;*.mp4;*.mov;*.pdf;*.docx;*.xlsx"),
            ("Imágenes", "*.jpg;*.jpeg;*.png;*.tiff;*.bmp;*.gif"),
            ("Audio", "*.mp3;*.wav;*.flac;*.aac;*.ogg"),
            ("Video", "*.mp4;*.mov;*.avi;*.mkv;*.wmv"),
            ("Documentos", "*.pdf;*.docx;*.xlsx;*.pptx"),
            ("Todos los archivos", "*.*")
        ]
        
        filename = filedialog.askopenfilename(
            title="Seleccionar archivo para analizar",
            filetypes=filetypes
        )
        
        if filename:
            self.selected_file_var.set(filename)
            self.clear_file_list()
            self.files_listbox.insert(END, filename)
            self.update_status(f"📁 Archivo seleccionado: {Path(filename).name}")
    
    def select_multiple_files(self):
        """📁 Selecciona múltiples archivos"""
        filetypes = [
            ("Todos los soportados", "*.jpg;*.jpeg;*.png;*.tiff;*.mp3;*.wav;*.mp4;*.mov;*.pdf;*.docx;*.xlsx"),
            ("Imágenes", "*.jpg;*.jpeg;*.png;*.tiff;*.bmp;*.gif"),
            ("Audio", "*.mp3;*.wav;*.flac;*.aac;*.ogg"),
            ("Video", "*.mp4;*.mov;*.avi;*.mkv;*.wmv"),
            ("Documentos", "*.pdf;*.docx;*.xlsx;*.pptx"),
            ("Todos los archivos", "*.*")
        ]
        
        filenames = filedialog.askopenfilenames(
            title="Seleccionar múltiples archivos",
            filetypes=filetypes
        )
        
        if filenames:
            self.clear_file_list()
            for filename in filenames:
                self.files_listbox.insert(END, filename)
            
            self.selected_file_var.set(f"{len(filenames)} archivos seleccionados")
            self.update_status(f"📁 {len(filenames)} archivos seleccionados")
    
    def select_url(self):
        """🌐 Ventana para ingresar URL"""
        url_window = Toplevel(self.root)
        url_window.title("🌐 Descargar desde URL")
        url_window.geometry("500x200")
        url_window.resizable(False, False)
        
        # Centrar ventana
        url_window.transient(self.root)
        url_window.grab_set()
        
        # Contenido
        ttk.Label(url_window, text="🌐 Descargar y analizar desde URL", style='Header.TLabel').pack(pady=10)
        
        ttk.Label(url_window, text="URL del archivo:").pack(pady=(10, 5))
        
        url_var = StringVar()
        url_entry = ttk.Entry(url_window, textvariable=url_var, width=60)
        url_entry.pack(pady=5, padx=20, fill=X)
        url_entry.focus()
        
        # Checkbutton para confirmar descarga
        allow_download_var = BooleanVar()
        ttk.Checkbutton(url_window, text="✅ Autorizar descarga (solo de sitios confiables)", variable=allow_download_var).pack(pady=10)
        
        # Botones
        button_frame = ttk.Frame(url_window)
        button_frame.pack(pady=10)
        
        def download_and_add():
            url = url_var.get().strip()
            if not url:
                messagebox.showerror("Error", "Por favor ingresa una URL")
                return
            
            if not allow_download_var.get():
                messagebox.showerror("Error", "Debes autorizar la descarga")
                return
            
            # Aquí iría la lógica de descarga
            messagebox.showinfo("Info", "Función de descarga en desarrollo")
            url_window.destroy()
        
        ttk.Button(button_frame, text="📥 Descargar", command=download_and_add).pack(side=LEFT, padx=5)
        ttk.Button(button_frame, text="❌ Cancelar", command=url_window.destroy).pack(side=LEFT, padx=5)
    
    def select_save_location(self):
        """📂 Selecciona ubicación de guardado"""
        directory = filedialog.askdirectory(
            title="Seleccionar carpeta para guardar resultados",
            initialdir=self.save_location_var.get()
        )
        
        if directory:
            self.save_location_var.set(directory)
    
    def clear_file_list(self):
        """🗑️ Limpia la lista de archivos"""
        self.files_listbox.delete(0, END)
        self.selected_file_var.set("")
    
    def start_analysis(self):
        """🚀 Inicia el análisis en thread separado"""
        files = list(self.files_listbox.get(0, END))
        
        if not files:
            messagebox.showwarning("Advertencia", "No hay archivos seleccionados para analizar")
            return
        
        if self.processing:
            messagebox.showinfo("Info", "Ya hay un análisis en proceso")
            return
        
        # Verificar que existan los archivos
        valid_files = [f for f in files if os.path.exists(f)]
        
        if not valid_files:
            messagebox.showerror("Error", "No se encontraron archivos válidos")
            return
        
        # Confirmar si hay muchos archivos
        if len(valid_files) > 10:
            if not messagebox.askyesno("Confirmación", f"¿Analizar {len(valid_files)} archivos?\nEsto puede tomar tiempo."):
                return
        
        # Iniciar análisis en thread separado
        self.processing = True
        self.analyze_btn.config(state='disabled', text='🔄 Analizando...')
        self.progress_var.set(0)
        
        thread = threading.Thread(target=self.analyze_files_thread, args=(valid_files,))
        thread.daemon = True
        thread.start()
    
    def analyze_files_thread(self, files: List[str]):
        """🔍 Análisis en thread separado"""
        try:
            results = []
            total_files = len(files)
            
            # Configurar extractor
            self.extractor = MetadataExtractor(verbose=self.verbose_var.get())
            
            for i, file_path in enumerate(files):
                # Actualizar progreso
                progress = (i / total_files) * 100
                self.root.after(0, lambda p=progress: self.progress_var.set(p))
                self.root.after(0, lambda f=Path(file_path).name: self.update_status(f"🔍 Analizando: {f}"))
                
                try:
                    result = self.extractor.extract_metadata(file_path)
                    results.append(result)
                except Exception as e:
                    results.append({
                        'file': Path(file_path).name,
                        'error': str(e),
                        'metadata': {},
                        'geo': {}
                    })
            
            # Completar progreso
            self.root.after(0, lambda: self.progress_var.set(100))
            
            # Mostrar resultados
            self.root.after(0, lambda: self.show_results(results))
            
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", f"Error durante el análisis: {e}"))
        
        finally:
            # Restaurar interfaz
            self.root.after(0, self.analysis_complete)
    
    def analysis_complete(self):
        """✅ Completa el análisis y restaura interfaz"""
        self.processing = False
        self.analyze_btn.config(state='normal', text='🔍 Analizar')
        self.update_status("✅ Análisis completado")
    
    def show_results(self, results: List[Dict[str, Any]]):
        """📊 Muestra los resultados en las pestañas"""
        self.current_results = results
        
        # Pestaña de resultados formateados
        self.results_text.delete(1.0, END)
        
        if len(results) == 1:
            # Un solo archivo
            formatted = format_output(results[0], self.format_var.get())
            self.results_text.insert(1.0, formatted)
        else:
            # Múltiples archivos
            for i, result in enumerate(results, 1):
                self.results_text.insert(END, f"\n{'='*60}\n")
                self.results_text.insert(END, f"📄 ARCHIVO {i} DE {len(results)}\n")
                self.results_text.insert(END, f"{'='*60}\n\n")
                
                formatted = format_output(result, self.format_var.get())
                self.results_text.insert(END, formatted)
                self.results_text.insert(END, "\n")
        
        # Pestaña JSON Raw
        self.json_text.delete(1.0, END)
        json_output = json.dumps(results, indent=2, ensure_ascii=False)
        self.json_text.insert(1.0, json_output)
        
        # Pestaña de estadísticas
        self.stats_text.delete(1.0, END)
        stats = self.generate_statistics(results)
        self.stats_text.insert(1.0, stats)
        
        # Auto-guardar si está habilitado
        if self.auto_save_var.get():
            self.auto_save_results()
        
        # Actualizar estado
        successful = len([r for r in results if 'error' not in r])
        failed = len(results) - successful
        self.update_status(f"✅ Completado: {successful} exitosos, {failed} errores")
    
    def generate_statistics(self, results: List[Dict[str, Any]]) -> str:
        """📈 Genera estadísticas de los resultados"""
        successful = [r for r in results if 'error' not in r]
        failed = [r for r in results if 'error' in r]
        
        stats = []
        stats.append("📊 ESTADÍSTICAS DEL ANÁLISIS")
        stats.append("=" * 50)
        stats.append("")
        
        # Resumen general
        stats.append("📈 Resumen General:")
        stats.append(f"   📄 Total de archivos: {len(results)}")
        stats.append(f"   ✅ Procesados exitosamente: {len(successful)}")
        stats.append(f"   ❌ Errores: {len(failed)}")
        stats.append(f"   📊 Tasa de éxito: {len(successful)/len(results)*100:.1f}%")
        stats.append("")
        
        if successful:
            # Análisis por tipo
            types = {}
            for result in successful:
                file_type = result.get('type', 'unknown')
                types[file_type] = types.get(file_type, 0) + 1
            
            stats.append("🗂️ Tipos de Archivo:")
            for file_type, count in sorted(types.items()):
                stats.append(f"   📋 {file_type}: {count}")
            stats.append("")
            
            # Archivos con GPS
            with_gps = len([r for r in successful if r.get('geo')])
            stats.append(f"🌍 Archivos con datos GPS: {with_gps}")
            stats.append("")
            
            # Análisis de metadatos
            metadata_counts = []
            for result in successful:
                metadata = result.get('metadata', {})
                count = len([k for k in metadata.keys() if not k.startswith('error')])
                metadata_counts.append(count)
            
            if metadata_counts:
                stats.append("📊 Análisis de Metadatos:")
                stats.append(f"   📈 Promedio de campos: {sum(metadata_counts)/len(metadata_counts):.1f}")
                stats.append(f"   📊 Máximo de campos: {max(metadata_counts)}")
                stats.append(f"   📊 Mínimo de campos: {min(metadata_counts)}")
                stats.append("")
        
        if failed:
            stats.append("❌ Archivos con Errores:")
            for result in failed:
                file_name = result.get('file', 'Desconocido')
                error = result.get('error', 'Error desconocido')
                stats.append(f"   💥 {file_name}: {error}")
        
        return "\n".join(stats)
    
    def save_results(self):
        """💾 Guarda los resultados en archivo"""
        if not self.current_results:
            messagebox.showwarning("Advertencia", "No hay resultados para guardar")
            return
        
        # Determinar formato de archivo
        format_extensions = {
            'json': '.json',
            'csv': '.csv', 
            'table': '.txt'
        }
        
        current_format = self.format_var.get()
        extension = format_extensions.get(current_format, '.txt')
        
        # Generar nombre sugerido
        timestamp = int(time.time())
        if len(self.current_results) == 1:
            base_name = self.current_results[0].get('file', 'resultado')
            base_name = Path(base_name).stem
            suggested_name = f"{base_name}_metadatos_{timestamp}{extension}"
        else:
            suggested_name = f"metadatos_lote_{timestamp}{extension}"
        
        # Diálogo de guardado
        filename = filedialog.asksaveasfilename(
            title="Guardar resultados",
            initialdir=self.save_location_var.get(),
            initialfile=suggested_name,
            filetypes=[
                (f"Archivo {current_format.upper()}", f"*{extension}"),
                ("Todos los archivos", "*.*")
            ]
        )
        
        if filename:
            try:
                if len(self.current_results) == 1:
                    # Un solo archivo
                    content = format_output(self.current_results[0], current_format)
                else:
                    # Múltiples archivos
                    if current_format == 'json':
                        content = json.dumps(self.current_results, indent=2, ensure_ascii=False)
                    else:
                        parts = []
                        for i, result in enumerate(self.current_results, 1):
                            parts.append(f"\n{'='*60}")
                            parts.append(f"ARCHIVO {i} DE {len(self.current_results)}")
                            parts.append(f"{'='*60}\n")
                            parts.append(format_output(result, current_format))
                        content = "\n".join(parts)
                
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(content)
                
                messagebox.showinfo("Éxito", f"Resultados guardados en:\n{filename}")
                self.update_status(f"💾 Guardado: {Path(filename).name}")
                
            except Exception as e:
                messagebox.showerror("Error", f"Error guardando archivo:\n{e}")
    
    def auto_save_results(self):
        """💾 Guardado automático"""
        if not self.current_results:
            return
        
        try:
            save_dir = Path(self.save_location_var.get())
            timestamp = int(time.time())
            
            if len(self.current_results) == 1:
                base_name = self.current_results[0].get('file', 'resultado')
                base_name = Path(base_name).stem
                filename = f"{base_name}_auto_{timestamp}.json"
            else:
                filename = f"metadatos_auto_{timestamp}.json"
            
            filepath = save_dir / filename
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(self.current_results, f, indent=2, ensure_ascii=False)
            
            self.update_status(f"💾 Auto-guardado: {filename}")
            
        except Exception as e:
            self.update_status(f"⚠️ Error auto-guardado: {e}")
    
    def copy_results(self):
        """📋 Copia resultados al portapapeles"""
        if not self.current_results:
            messagebox.showwarning("Advertencia", "No hay resultados para copiar")
            return
        
        try:
            # Obtener contenido de la pestaña activa
            current_tab = self.notebook.select()
            tab_text = self.notebook.tab(current_tab, "text")
            
            if "Resultados" in tab_text:
                content = self.results_text.get(1.0, END)
            elif "JSON" in tab_text:
                content = self.json_text.get(1.0, END)
            elif "Estadísticas" in tab_text:
                content = self.stats_text.get(1.0, END)
            else:
                content = json.dumps(self.current_results, indent=2, ensure_ascii=False)
            
            self.root.clipboard_clear()
            self.root.clipboard_append(content)
            self.root.update()
            
            messagebox.showinfo("Éxito", "Resultados copiados al portapapeles")
            self.update_status("📋 Resultados copiados")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error copiando al portapapeles:\n{e}")
    
    def clear_results(self):
        """🔄 Limpia los resultados"""
        self.results_text.delete(1.0, END)
        self.json_text.delete(1.0, END)
        self.stats_text.delete(1.0, END)
        self.current_results = None
        self.progress_var.set(0)
        self.update_status("🔄 Resultados limpiados")
    
    def update_status(self, message: str):
        """📊 Actualiza mensaje de estado"""
        self.status_var.set(message)
        self.root.update_idletasks()
    
    def load_settings(self):
        """📥 Carga configuración guardada"""
        try:
            settings_file = Path.home() / '.metadatos_bot_gui.json'
            if settings_file.exists():
                with open(settings_file, 'r', encoding='utf-8') as f:
                    settings = json.load(f)
                
                self.format_var.set(settings.get('format', 'table'))
                self.verbose_var.set(settings.get('verbose', False))
                self.auto_save_var.set(settings.get('auto_save', False))
                self.save_location_var.set(settings.get('save_location', str(Path.home() / 'Desktop')))
        except:
            pass  # Usar valores por defecto
    
    def save_settings(self):
        """💾 Guarda configuración actual"""
        try:
            settings = {
                'format': self.format_var.get(),
                'verbose': self.verbose_var.get(),
                'auto_save': self.auto_save_var.get(),
                'save_location': self.save_location_var.get()
            }
            
            settings_file = Path.home() / '.metadatos_bot_gui.json'
            with open(settings_file, 'w', encoding='utf-8') as f:
                json.dump(settings, f, indent=2)
        except:
            pass
    
    def on_closing(self):
        """🚪 Maneja el cierre de la ventana"""
        if self.processing:
            if messagebox.askyesno("Confirmación", "Hay un análisis en proceso.\n¿Salir de todas formas?"):
                self.save_settings()
                self.root.destroy()
        else:
            self.save_settings()
            self.root.destroy()
    
    def run(self):
        """🚀 Ejecuta la interfaz gráfica"""
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            pass

# Función para crear menú en la barra
def create_menu(gui):
    """📋 Crear menú de la aplicación"""
    menubar = Menu(gui.root)
    gui.root.config(menu=menubar)
    
    # Menú Archivo
    file_menu = Menu(menubar, tearoff=0)
    menubar.add_cascade(label="📁 Archivo", menu=file_menu)
    file_menu.add_command(label="📂 Abrir archivo...", command=gui.select_file)
    file_menu.add_command(label="📁 Abrir múltiples...", command=gui.select_multiple_files)
    file_menu.add_separator()
    file_menu.add_command(label="💾 Guardar resultados...", command=gui.save_results)
    file_menu.add_separator()
    file_menu.add_command(label="🚪 Salir", command=gui.on_closing)
    
    # Menú Herramientas
    tools_menu = Menu(menubar, tearoff=0)
    menubar.add_cascade(label="🔧 Herramientas", menu=tools_menu)
    tools_menu.add_command(label="🗑️ Limpiar resultados", command=gui.clear_results)
    tools_menu.add_command(label="📋 Copiar resultados", command=gui.copy_results)
    
    # Menú Ayuda
    help_menu = Menu(menubar, tearoff=0)
    menubar.add_cascade(label="❓ Ayuda", menu=help_menu)
    
    def show_about():
        about_text = """🤖 METADATOS_BOT v2.0.0 Pro
        
Extractor profesional de metadatos para archivos multimedia y documentos.

👨‍💻 Desarrollado por: Alvaro Manzo
🔗 GitHub: https://github.com/Alvaro-Manzo/METADATOS_BOT
📄 Licencia: MIT

Soporta:
📸 Imágenes (EXIF, GPS)
🎵 Audio (Tags, calidad)  
🎥 Video (Codec, duración)
📄 PDFs (Propiedades)
📊 Office (Metadatos)"""
        
        messagebox.showinfo("Acerca de METADATOS_BOT", about_text)
    
    help_menu.add_command(label="📖 Acerca de...", command=show_about)

if __name__ == '__main__':
    try:
        app = GUIInterface()
        create_menu(app)
        app.run()
    except Exception as e:
        print(f"❌ Error iniciando GUI: {e}")
        print("💡 Asegúrate de tener tkinter instalado")
        sys.exit(1)
