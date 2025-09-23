"""
Generador de Números Pseudoaleatorios - Mersenne Twister
Interfaz gráfica principal con análisis estadístico y visualizaciones

Autor: Asistente IA
Fecha: 2024
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import threading
import time
from typing import List, Dict, Any

# Importar módulos del proyecto
from mersenne_twister import MersenneTwister, generar_secuencia
from estadisticas import AnalizadorEstadistico
from comparador import ComparadorAlgoritmos
from visualizador import Visualizador


class GeneradorMersenneApp:
    """
    Aplicación principal con interfaz gráfica para el generador Mersenne Twister
    """
    
    def __init__(self):
        """
        Inicializa la aplicación
        """
        self.root = tk.Tk()
        self.root.title("Generador Mersenne Twister MT19937")
        self.root.geometry("1200x800")
        self.root.configure(bg='white')
        
        # Variables de control
        self.semilla_var = tk.StringVar(value="12345")
        self.cantidad_var = tk.StringVar(value="1000")
        self.semilla_aleatoria_var = tk.BooleanVar()
        
        # Datos generados
        self.datos_actuales = []
        self.resultados_estadisticos = {}
        
        # Componentes
        self.comparador = ComparadorAlgoritmos()
        self.visualizador = Visualizador()
        
        # Crear interfaz
        self.crear_interfaz()
        
        # Configurar estilo
        self.configurar_estilo()
    
    def configurar_estilo(self):
        """
        Configura el estilo visual de la aplicación
        """
        style = ttk.Style()
        style.theme_use('clam')
        
        # Colores principales basados en la interfaz de referencia
        self.colores = {
            'azul_principal': '#4A90E2',      # Azul brillante para cabeceras
            'verde_principal': '#7ED321',     # Verde brillante para información
            'amarillo_principal': '#F5A623',   # Amarillo para limpiar
            'gris_oscuro': '#4A4A4A',         # Gris oscuro para texto
            'gris_claro': '#9B9B9B',          # Gris claro para texto secundario
            'blanco': '#FFFFFF',              # Blanco puro
            'fondo_gris': '#F8F8F8'           # Fondo gris muy claro
        }
        
        # Configurar estilos de botones
        style.configure('Azul.TButton', 
                       background=self.colores['azul_principal'],
                       foreground='white',
                       font=('Segoe UI', 10, 'bold'),
                       borderwidth=0,
                       focuscolor='none',
                       padding=(15, 8))
        
        style.configure('Verde.TButton', 
                       background=self.colores['verde_principal'],
                       foreground='white',
                       font=('Segoe UI', 10, 'bold'),
                       borderwidth=0,
                       focuscolor='none',
                       padding=(15, 8))
        
        style.configure('Amarillo.TButton', 
                       background=self.colores['amarillo_principal'],
                       foreground='white',
                       font=('Segoe UI', 10, 'bold'),
                       borderwidth=0,
                       focuscolor='none',
                       padding=(15, 8))
        
        style.configure('Gris.TButton', 
                       background=self.colores['gris_oscuro'],
                       foreground='white',
                       font=('Segoe UI', 10, 'bold'),
                       borderwidth=0,
                       focuscolor='none',
                       padding=(15, 8))
        
        # Configurar otros elementos
        style.configure('TLabel', 
                       background='white', 
                       foreground=self.colores['gris_oscuro'],
                       font=('Segoe UI', 10))
        
        style.configure('TEntry', 
                       font=('Segoe UI', 10),
                       fieldbackground='white',
                       borderwidth=1,
                       relief='solid')
        
        style.configure('TFrame', background='white')
        
        # Configurar Checkbutton
        style.configure('TCheckbutton',
                       background='white',
                       foreground=self.colores['gris_oscuro'],
                       font=('Segoe UI', 10),
                       focuscolor='none')
        
        style.map('TCheckbutton',
                 background=[('active', 'white'),
                           ('selected', 'white')])
        
        # Configurar LabelFrame con colores de cabecera
        style.configure('CabeceraAzul.TLabelframe', 
                       background='white',
                       borderwidth=2,
                       relief='solid',
                       bordercolor='#CCCCCC')
        
        style.configure('CabeceraAzul.TLabelframe.Label',
                       background='white',
                       foreground=self.colores['gris_oscuro'],
                       font=('Segoe UI', 12, 'bold'),
                       padding=(15, 8))
        
        style.configure('CabeceraVerde.TLabelframe', 
                       background='white',
                       borderwidth=2,
                       relief='solid',
                       bordercolor='#CCCCCC')
        
        style.configure('CabeceraVerde.TLabelframe.Label',
                       background='white',
                       foreground=self.colores['gris_oscuro'],
                       font=('Segoe UI', 12, 'bold'),
                       padding=(15, 8))
        
        # Configurar efectos hover para botones
        style.map('Azul.TButton',
                 background=[('active', '#3A7BD5')])
        style.map('Verde.TButton',
                 background=[('active', '#6BC41A')])
        style.map('Amarillo.TButton',
                 background=[('active', '#E6960A')])
        style.map('Gris.TButton',
                 background=[('active', '#3A3A3A')])
    
    def crear_interfaz(self):
        """
        Crea la interfaz gráfica principal
        """
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Título
        titulo = ttk.Label(main_frame, text="Generador Mersenne Twister MT19937", 
                          font=('Segoe UI', 18, 'bold'))
        titulo.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Panel de controles
        self.crear_panel_controles(main_frame)
        
        # Panel de resultados
        self.crear_panel_resultados(main_frame)
        
        # Panel de información
        self.crear_panel_informacion(main_frame)
    
    def crear_panel_controles(self, parent):
        """
        Crea el panel de controles de entrada
        """
        # Frame de controles
        controles_frame = ttk.LabelFrame(parent, text="Parámetros de Generación", padding="10", style='CabeceraAzul.TLabelframe')
        controles_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Semilla inicial
        ttk.Label(controles_frame, text="Semilla inicial (X₀):").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        semilla_entry = ttk.Entry(controles_frame, textvariable=self.semilla_var, width=15)
        semilla_entry.grid(row=0, column=1, sticky=tk.W, padx=(0, 20))
        
        # Checkbox para semilla aleatoria
        semilla_check = ttk.Checkbutton(controles_frame, text="Usar semilla aleatoria del sistema", 
                                       variable=self.semilla_aleatoria_var,
                                       command=self.toggle_semilla_aleatoria)
        semilla_check.grid(row=0, column=2, sticky=tk.W)
        
        # Cantidad de números
        ttk.Label(controles_frame, text="Cantidad de números:").grid(row=1, column=0, sticky=tk.W, padx=(0, 10), pady=(10, 0))
        cantidad_entry = ttk.Entry(controles_frame, textvariable=self.cantidad_var, width=15)
        cantidad_entry.grid(row=1, column=1, sticky=tk.W, padx=(0, 20), pady=(10, 0))
        
        # Botones de control
        botones_frame = ttk.Frame(controles_frame)
        botones_frame.grid(row=2, column=0, columnspan=3, pady=(20, 0))
        
        ttk.Button(botones_frame, text="Generar", command=self.generar_numeros, style='Azul.TButton').pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(botones_frame, text="Limpiar", command=self.limpiar_resultados, style='Amarillo.TButton').pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(botones_frame, text="Ejemplo", command=self.cargar_ejemplo, style='Verde.TButton').pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(botones_frame, text="Comparar", command=self.comparar_algoritmos, style='Azul.TButton').pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(botones_frame, text="Estadísticas", command=self.mostrar_estadisticas, style='Verde.TButton').pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(botones_frame, text="Gráficos", command=self.mostrar_graficos, style='Azul.TButton').pack(side=tk.LEFT)
    
    def crear_panel_resultados(self, parent):
        """
        Crea el panel de resultados con tabla
        """
        # Frame de resultados
        resultados_frame = ttk.LabelFrame(parent, text="Resultados", padding="10", style='CabeceraAzul.TLabelframe')
        resultados_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        resultados_frame.columnconfigure(0, weight=1)
        resultados_frame.rowconfigure(1, weight=1)
        
        # Crear Treeview para mostrar resultados
        columns = ('i', 'Xi', 'ri')
        self.tree = ttk.Treeview(resultados_frame, columns=columns, show='headings', height=15)
        
        # Configurar columnas
        self.tree.heading('i', text='Índice (i)')
        self.tree.heading('Xi', text='Xi (Valor Generado)')
        self.tree.heading('ri', text='ri (Normalizado)')
        
        self.tree.column('i', width=80, anchor='center')
        self.tree.column('Xi', width=150, anchor='center')
        self.tree.column('ri', width=150, anchor='center')
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(resultados_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Grid
        self.tree.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=1, column=1, sticky=(tk.N, tk.S))
        
        # Botones de exportación
        export_frame = ttk.Frame(resultados_frame)
        export_frame.grid(row=2, column=0, columnspan=2, pady=(10, 0))
        
        ttk.Button(export_frame, text="Exportar CSV", command=self.exportar_csv, style='Verde.TButton').pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(export_frame, text="Copiar al Portapapeles", command=self.copiar_resultados, style='Azul.TButton').pack(side=tk.LEFT)
    
    def crear_panel_informacion(self, parent):
        """
        Crea el panel de información y estadísticas
        """
        # Frame de información
        info_frame = ttk.LabelFrame(parent, text="Información del Algoritmo", padding="10", style='CabeceraVerde.TLabelframe')
        info_frame.grid(row=2, column=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        info_frame.columnconfigure(0, weight=1)
        info_frame.rowconfigure(1, weight=1)
        
        # Información básica
        info_text = tk.Text(info_frame, height=20, width=40, wrap=tk.WORD)
        info_scrollbar = ttk.Scrollbar(info_frame, orient=tk.VERTICAL, command=info_text.yview)
        info_text.configure(yscrollcommand=info_scrollbar.set)
        
        info_text.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        info_scrollbar.grid(row=1, column=1, sticky=(tk.N, tk.S))
        
        self.info_text = info_text
        
        # Información inicial
        self.actualizar_informacion_inicial()
    
    def toggle_semilla_aleatoria(self):
        """
        Alterna entre semilla manual y aleatoria
        """
        if self.semilla_aleatoria_var.get():
            self.semilla_var.set("")
        else:
            self.semilla_var.set("12345")
    
    def generar_numeros(self):
        """
        Genera números pseudoaleatorios usando Mersenne Twister
        """
        try:
            # Validar entrada
            if self.semilla_aleatoria_var.get():
                semilla = None
            else:
                semilla = int(self.semilla_var.get())
            
            cantidad = int(self.cantidad_var.get())
            
            if cantidad <= 0:
                messagebox.showerror("Error", "La cantidad debe ser mayor que 0")
                return
            
            if cantidad > 10000:
                respuesta = messagebox.askyesno("Confirmación", 
                    f"Generar {cantidad} números puede tomar tiempo. ¿Continuar?")
                if not respuesta:
                    return
            
            # Generar números en un hilo separado para no bloquear la UI
            threading.Thread(target=self._generar_numeros_thread, 
                           args=(semilla, cantidad), daemon=True).start()
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar números: {str(e)}")
    
    def _generar_numeros_thread(self, semilla, cantidad):
        """
        Hilo para generar números (evita bloquear la UI)
        """
        try:
            # Crear generador
            mt = MersenneTwister(semilla)
            
            # Generar números
            datos = []
            for i in range(cantidad):
                valor_generado = mt.extract_number()
                valor_normalizado = valor_generado / (2**32)
                datos.append((i, valor_generado, valor_normalizado))
            
            # Actualizar UI en el hilo principal
            self.root.after(0, self._actualizar_resultados, datos)
            
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", f"Error en generación: {str(e)}"))
    
    def _actualizar_resultados(self, datos):
        """
        Actualiza la tabla de resultados
        """
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Agregar datos
        self.datos_actuales = [d[2] for d in datos]  # Solo valores normalizados
        
        # Mostrar primeros 1000 resultados en la tabla
        max_mostrar = min(1000, len(datos))
        for i in range(max_mostrar):
            self.tree.insert('', 'end', values=(
                f"{datos[i][0]:,}",
                f"{datos[i][1]:,}",
                f"{datos[i][2]:.6f}"
            ))
        
        if len(datos) > 1000:
            self.tree.insert('', 'end', values=("...", "...", "..."))
            self.tree.insert('', 'end', values=(
                f"{datos[-1][0]:,}",
                f"{datos[-1][1]:,}",
                f"{datos[-1][2]:.6f}"
            ))
        
        # Actualizar información
        self.actualizar_informacion_generacion(datos)
    
    def actualizar_informacion_generacion(self, datos):
        """
        Actualiza la información después de generar números
        """
        if not datos:
            return
        
        # Información básica
        cantidad = len(datos)
        semilla_usada = datos[0][1] if datos else 0
        
        # Estadísticas básicas
        valores = [d[2] for d in datos]
        promedio = sum(valores) / len(valores)
        varianza = sum((x - promedio) ** 2 for x in valores) / len(valores)
        desv_est = varianza ** 0.5
        
        info = f"""INFORMACIÓN DE GENERACIÓN
═══════════════════════════════════════

Cantidad generada: {cantidad:,} números
Semilla utilizada: {semilla_usada:,}

ESTADÍSTICAS BÁSICAS
────────────────────
Promedio: {promedio:.6f}
Varianza: {varianza:.6f}
Desviación estándar: {desv_est:.6f}
Mínimo: {min(valores):.6f}
Máximo: {max(valores):.6f}

ALGORITMO MERSENNE TWISTER
──────────────────────────
Período: 2^19937 - 1
Estado interno: 624 números de 32 bits
Calidad: Excelente distribución estadística
Velocidad: Alta eficiencia computacional

CARACTERÍSTICAS
───────────────
✓ Período extremadamente largo
✓ Excelente distribución uniforme
✓ Pasa pruebas estadísticas estándar
✓ Eficiente computacionalmente
✓ Sin patrones detectables"""
        
        self.info_text.delete(1.0, tk.END)
        self.info_text.insert(1.0, info)
    
    def actualizar_informacion_inicial(self):
        """
        Muestra información inicial del algoritmo
        """
        info = """ALGORITMO MERSENNE TWISTER MT19937
═══════════════════════════════════════

DESCRIPCIÓN
───────────
El Mersenne Twister es un generador de números
pseudoaleatorios desarrollado en 1997 por
Makoto Matsumoto y Takuji Nishimura.

CARACTERÍSTICAS PRINCIPALES
──────────────────────────
• Período: 2^19937 - 1 (prácticamente infinito)
• Estado interno: 624 números de 32 bits
• Excelente distribución estadística
• Eficiente computacionalmente
• Pasa todas las pruebas estándar

PARÁMETROS DEL ALGORITMO
─────────────────────────
• w = 32 (tamaño de palabra)
• n = 624 (grado de recurrencia)
• m = 397 (punto medio)
• r = 31 (separación de bits)
• a = 0x9908B0DF (coeficiente matriz)

INSTRUCCIONES DE USO
─────────────────────
1. Ingrese una semilla inicial (o use aleatoria)
2. Especifique la cantidad de números a generar
3. Haga clic en "Generar" para crear la secuencia
4. Use "Estadísticas" para análisis detallado
5. Use "Gráficos" para visualizaciones
6. Use "Comparar" para comparar con otros métodos

PRUEBAS ESTADÍSTICAS
────────────────────
• Chi-cuadrado para uniformidad
• Correlación serial
• Prueba de runs (rachas)
• Kolmogorov-Smirnov"""
        
        self.info_text.delete(1.0, tk.END)
        self.info_text.insert(1.0, info)
    
    def limpiar_resultados(self):
        """
        Limpia todos los resultados
        """
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Limpiar datos
        self.datos_actuales = []
        self.resultados_estadisticos = {}
        
        # Restaurar información inicial
        self.actualizar_informacion_inicial()
    
    def cargar_ejemplo(self):
        """
        Carga un ejemplo predefinido
        """
        self.semilla_var.set("12345")
        self.cantidad_var.set("1000")
        self.semilla_aleatoria_var.set(False)
        messagebox.showinfo("Ejemplo", "Ejemplo cargado:\nSemilla: 12345\nCantidad: 1000")
    
    def mostrar_estadisticas(self):
        """
        Muestra análisis estadístico detallado
        """
        if not self.datos_actuales:
            messagebox.showwarning("Advertencia", "Primero genere algunos números")
            return
        
        try:
            # Crear ventana de estadísticas
            stats_window = tk.Toplevel(self.root)
            stats_window.title("Análisis Estadístico Detallado")
            stats_window.geometry("800x600")
            
            # Crear analizador
            analizador = AnalizadorEstadistico(self.datos_actuales)
            calidad = analizador.evaluar_calidad()
            
            # Frame principal
            main_frame = ttk.Frame(stats_window, padding="10")
            main_frame.pack(fill=tk.BOTH, expand=True)
            
            # Título
            ttk.Label(main_frame, text="Análisis Estadístico Detallado", 
                     font=('Arial', 14, 'bold')).pack(pady=(0, 20))
            
            # Texto con resultados
            text_frame = ttk.Frame(main_frame)
            text_frame.pack(fill=tk.BOTH, expand=True)
            
            text_widget = tk.Text(text_frame, wrap=tk.WORD, font=('Courier', 10))
            scrollbar = ttk.Scrollbar(text_frame, orient=tk.VERTICAL, command=text_widget.yview)
            text_widget.configure(yscrollcommand=scrollbar.set)
            
            text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            
            # Generar reporte
            reporte = self._generar_reporte_estadistico(calidad)
            text_widget.insert(1.0, reporte)
            text_widget.config(state=tk.DISABLED)
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar estadísticas: {str(e)}")
    
    def _generar_reporte_estadistico(self, calidad):
        """
        Genera un reporte estadístico detallado
        """
        detalles = calidad['detalles']
        
        reporte = f"""
ANÁLISIS ESTADÍSTICO DETALLADO
═══════════════════════════════════════

EVALUACIÓN GENERAL
──────────────────
Puntuación: {calidad['puntuacion']:.1f}%
Nivel de calidad: {calidad['nivel']}
Pruebas pasadas: {calidad['pruebas_pasadas']}/{calidad['total_pruebas']}

ESTADÍSTICAS BÁSICAS
────────────────────
Cantidad: {detalles['estadisticas_basicas']['cantidad']:,}
Promedio: {detalles['estadisticas_basicas']['promedio']:.6f}
Mediana: {detalles['estadisticas_basicas']['mediana']:.6f}
Varianza: {detalles['estadisticas_basicas']['varianza']:.6f}
Desviación estándar: {detalles['estadisticas_basicas']['desviacion_estandar']:.6f}
Mínimo: {detalles['estadisticas_basicas']['minimo']:.6f}
Máximo: {detalles['estadisticas_basicas']['maximo']:.6f}
Rango: {detalles['estadisticas_basicas']['rango']:.6f}

PRUEBA CHI-CUADRADO
───────────────────
Estadístico: {detalles['chi_cuadrado']['chi_cuadrado']:.4f}
Valor crítico: {detalles['chi_cuadrado']['valor_critico']:.4f}
P-valor: {detalles['chi_cuadrado']['p_valor']:.6f}
Resultado: {'✓ PASA' if detalles['chi_cuadrado']['pasa_prueba'] else '✗ NO PASA'}

CORRELACIÓN SERIAL
──────────────────
Correlación: {detalles['correlacion_serial']['correlacion']:.6f}
Z-score: {detalles['correlacion_serial']['z_score']:.4f}
P-valor: {detalles['correlacion_serial']['p_valor']:.6f}
Resultado: {'✓ PASA' if detalles['correlacion_serial']['pasa_prueba'] else '✗ NO PASA'}

PRUEBA DE RUNS
──────────────
Runs observados: {detalles['runs']['runs_observados']}
Runs esperados: {detalles['runs']['runs_esperados']:.2f}
Z-score: {detalles['runs']['z_score']:.4f}
P-valor: {detalles['runs']['p_valor']:.6f}
Resultado: {'✓ PASA' if detalles['runs']['pasa_prueba'] else '✗ NO PASA'}

KOLMOGOROV-SMIRNOV
──────────────────
Estadístico KS: {detalles['kolmogorov_smirnov']['ks_statistic']:.6f}
Valor crítico: {detalles['kolmogorov_smirnov']['valor_critico']:.6f}
P-valor: {detalles['kolmogorov_smirnov']['p_valor']:.6f}
Resultado: {'✓ PASA' if detalles['kolmogorov_smirnov']['pasa_prueba'] else '✗ NO PASA'}

INTERPRETACIÓN
──────────────
"""
        
        if calidad['puntuacion'] >= 90:
            reporte += "EXCELENTE: La secuencia muestra características de un generador de alta calidad."
        elif calidad['puntuacion'] >= 75:
            reporte += "BUENA: La secuencia cumple con la mayoría de las pruebas estadísticas."
        elif calidad['puntuacion'] >= 50:
            reporte += "ACEPTABLE: La secuencia pasa algunas pruebas pero puede tener limitaciones."
        else:
            reporte += "DEFICIENTE: La secuencia no cumple con los estándares de calidad esperados."
        
        return reporte
    
    def mostrar_graficos(self):
        """
        Muestra gráficos y visualizaciones
        """
        if not self.datos_actuales:
            messagebox.showwarning("Advertencia", "Primero genere algunos números")
            return
        
        try:
            # Validar y convertir datos a float
            datos_validos = []
            for dato in self.datos_actuales:
                try:
                    datos_validos.append(float(dato))
                except (ValueError, TypeError):
                    continue
            
            if not datos_validos:
                messagebox.showerror("Error", "No hay datos válidos para generar gráficos")
                return
            
            # Crear ventana de gráficos
            graphs_window = tk.Toplevel(self.root)
            graphs_window.title("Visualizaciones y Gráficos")
            graphs_window.geometry("1000x700")
            
            # Frame principal
            main_frame = ttk.Frame(graphs_window, padding="10")
            main_frame.pack(fill=tk.BOTH, expand=True)
            
            # Título
            ttk.Label(main_frame, text="Visualizaciones del Mersenne Twister", 
                     font=('Arial', 14, 'bold')).pack(pady=(0, 20))
            
            # Crear notebook para pestañas
            notebook = ttk.Notebook(main_frame)
            notebook.pack(fill=tk.BOTH, expand=True)
            
            # Pestaña 1: Histograma
            frame1 = ttk.Frame(notebook)
            notebook.add(frame1, text="Distribución")
            
            fig1 = self.visualizador.histograma_distribucion(
                datos_validos, "Distribución de Frecuencias - Mersenne Twister"
            )
            canvas1 = FigureCanvasTkAgg(fig1, frame1)
            canvas1.draw()
            canvas1.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            
            # Pestaña 2: Correlación serial
            frame2 = ttk.Frame(notebook)
            notebook.add(frame2, text="Correlación Serial")
            
            fig2 = self.visualizador.scatter_correlacion_serial(
                datos_validos, "Correlación Serial - Mersenne Twister"
            )
            canvas2 = FigureCanvasTkAgg(fig2, frame2)
            canvas2.draw()
            canvas2.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            
            # Pestaña 3: Secuencia
            frame3 = ttk.Frame(notebook)
            notebook.add(frame3, text="Secuencia")
            
            datos_secuencia = datos_validos[:500]  # Solo primeros 500
            fig3 = self.visualizador.grafico_secuencia(
                datos_secuencia, "Secuencia de Números - Mersenne Twister"
            )
            canvas3 = FigureCanvasTkAgg(fig3, frame3)
            canvas3.draw()
            canvas3.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            
            # Pestaña 4: Pruebas estadísticas
            frame4 = ttk.Frame(notebook)
            notebook.add(frame4, text="Pruebas Estadísticas")
            
            fig4 = self.visualizador.grafico_pruebas_estadisticas(
                datos_validos, "Pruebas Estadísticas - Mersenne Twister"
            )
            canvas4 = FigureCanvasTkAgg(fig4, frame4)
            canvas4.draw()
            canvas4.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar gráficos: {str(e)}")
    
    def comparar_algoritmos(self):
        """
        Compara Mersenne Twister con otros algoritmos
        """
        try:
            # Obtener parámetros
            if self.semilla_aleatoria_var.get():
                semilla = None
            else:
                semilla = int(self.semilla_var.get())
            
            cantidad = int(self.cantidad_var.get())
            
            if cantidad <= 0:
                messagebox.showerror("Error", "La cantidad debe ser mayor que 0")
                return
            
            # Crear ventana de comparación
            comp_window = tk.Toplevel(self.root)
            comp_window.title("Comparación de Algoritmos")
            comp_window.geometry("900x600")
            
            # Frame principal
            main_frame = ttk.Frame(comp_window, padding="10")
            main_frame.pack(fill=tk.BOTH, expand=True)
            
            # Título
            ttk.Label(main_frame, text="Comparación de Algoritmos", 
                     font=('Arial', 14, 'bold')).pack(pady=(0, 20))
            
            # Texto con resultados
            text_frame = ttk.Frame(main_frame)
            text_frame.pack(fill=tk.BOTH, expand=True)
            
            text_widget = tk.Text(text_frame, wrap=tk.WORD, font=('Courier', 10))
            scrollbar = ttk.Scrollbar(text_frame, orient=tk.VERTICAL, command=text_widget.yview)
            text_widget.configure(yscrollcommand=scrollbar.set)
            
            text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            
            # Generar comparación
            comparacion = self.comparador.comparar_todos(semilla, cantidad)
            reporte = self.comparador.generar_reporte(comparacion)
            
            text_widget.insert(1.0, reporte)
            text_widget.config(state=tk.DISABLED)
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")
        except Exception as e:
            messagebox.showerror("Error", f"Error en comparación: {str(e)}")
    
    def exportar_csv(self):
        """
        Exporta los resultados a un archivo CSV
        """
        if not self.datos_actuales:
            messagebox.showwarning("Advertencia", "No hay datos para exportar")
            return
        
        try:
            filename = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
                title="Guardar resultados como CSV"
            )
            
            if filename:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write("Indice,Xi,ri\n")
                    for i, valor in enumerate(self.datos_actuales):
                        f.write(f"{i},{int(valor * (2**32))},{valor:.6f}\n")
                
                messagebox.showinfo("Éxito", f"Resultados exportados a {filename}")
        
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar: {str(e)}")
    
    def copiar_resultados(self):
        """
        Copia los resultados al portapapeles
        """
        if not self.datos_actuales:
            messagebox.showwarning("Advertencia", "No hay datos para copiar")
            return
        
        try:
            # Crear texto para copiar
            texto = "Indice,Xi,ri\n"
            for i, valor in enumerate(self.datos_actuales[:100]):  # Solo primeros 100
                texto += f"{i},{int(valor * (2**32))},{valor:.6f}\n"
            
            if len(self.datos_actuales) > 100:
                texto += "...\n"
                texto += f"{len(self.datos_actuales)-1},{int(self.datos_actuales[-1] * (2**32))},{self.datos_actuales[-1]:.6f}\n"
            
            # Copiar al portapapeles
            self.root.clipboard_clear()
            self.root.clipboard_append(texto)
            
            messagebox.showinfo("Éxito", "Resultados copiados al portapapeles")
        
        except Exception as e:
            messagebox.showerror("Error", f"Error al copiar: {str(e)}")
    
    def ejecutar(self):
        """
        Ejecuta la aplicación
        """
        self.root.mainloop()


def main():
    """
    Función principal
    """
    try:
        app = GeneradorMersenneApp()
        app.ejecutar()
    except Exception as e:
        print(f"Error al ejecutar la aplicación: {e}")
        messagebox.showerror("Error", f"Error fatal: {e}")


if __name__ == "__main__":
    main()
