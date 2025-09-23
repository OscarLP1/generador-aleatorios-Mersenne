"""
Módulo de visualización para números pseudoaleatorios
Crea gráficos y visualizaciones para analizar la calidad de los generadores
"""

import matplotlib.pyplot as plt
import numpy as np
from typing import List, Dict, Tuple
import matplotlib.patches as patches
from mersenne_twister import generar_secuencia
from estadisticas import AnalizadorEstadistico
from comparador import ComparadorAlgoritmos


class Visualizador:
    """
    Clase para crear visualizaciones de números pseudoaleatorios
    """
    
    def __init__(self, estilo: str = 'default'):
        """
        Inicializa el visualizador
        
        Args:
            estilo (str): Estilo de matplotlib a usar
        """
        try:
            plt.style.use(estilo)
        except:
            # Si el estilo no está disponible, usar default
            plt.style.use('default')
        self.fig_size = (12, 8)
    
    def histograma_distribucion(self, datos: List[float], titulo: str = "Distribución de Frecuencias", 
                               bins: int = 20) -> plt.Figure:
        """
        Crea un histograma de la distribución de frecuencias
        
        Args:
            datos (List[float]): Secuencia de números pseudoaleatorios
            titulo (str): Título del gráfico
            bins (int): Número de intervalos
            
        Returns:
            plt.Figure: Figura del histograma
        """
        fig, ax = plt.subplots(figsize=self.fig_size)
        
        # Crear histograma
        n, bins_edges, patches = ax.hist(datos, bins=bins, alpha=0.7, color='skyblue', 
                                        edgecolor='black', linewidth=0.5)
        
        # Línea de distribución uniforme esperada
        altura_esperada = len(datos) / bins
        ax.axhline(y=altura_esperada, color='red', linestyle='--', linewidth=2, 
                   label=f'Uniforme esperada ({altura_esperada:.1f})')
        
        # Configurar gráfico
        ax.set_xlabel('Valor')
        ax.set_ylabel('Frecuencia')
        ax.set_title(titulo)
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        # Estadísticas en el gráfico
        media = np.mean(datos)
        std = np.std(datos)
        ax.text(0.02, 0.98, f'Media: {media:.4f}\nDesv. Est.: {std:.4f}', 
                transform=ax.transAxes, verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
        
        plt.tight_layout()
        return fig
    
    def scatter_correlacion_serial(self, datos: List[float], lag: int = 1, 
                                  titulo: str = "Correlación Serial") -> plt.Figure:
        """
        Crea un scatter plot para analizar correlación serial
        
        Args:
            datos (List[float]): Secuencia de números pseudoaleatorios
            lag (int): Desfase para la correlación
            titulo (str): Título del gráfico
            
        Returns:
            plt.Figure: Figura del scatter plot
        """
        fig, ax = plt.subplots(figsize=self.fig_size)
        
        # Validar lag
        try:
            lag = int(lag)
        except (ValueError, TypeError):
            lag = 1
        
        if len(datos) <= lag:
            ax.text(0.5, 0.5, 'Datos insuficientes para el lag especificado', 
                   ha='center', va='center', transform=ax.transAxes)
            return fig
        
        # Preparar datos para correlación serial
        datos_lag = datos[:-lag]
        datos_original = datos[lag:]
        
        # Crear scatter plot
        ax.scatter(datos_original, datos_lag, alpha=0.6, s=20, color='blue')
        
        # Calcular correlación
        correlacion = np.corrcoef(datos_original, datos_lag)[0, 1]
        
        # Configurar gráfico
        ax.set_xlabel(f'X(t)')
        ax.set_ylabel(f'X(t-{lag})')
        ax.set_title(f'{titulo} (lag={lag}, r={correlacion:.4f})')
        ax.grid(True, alpha=0.3)
        
        # Línea de tendencia
        z = np.polyfit(datos_original, datos_lag, 1)
        p = np.poly1d(z)
        ax.plot(datos_original, p(datos_original), "r--", alpha=0.8, linewidth=2)
        
        # Interpretación de la correlación
        if abs(correlacion) < 0.1:
            interpretacion = "Excelente independencia"
            color = 'green'
        elif abs(correlacion) < 0.3:
            interpretacion = "Buena independencia"
            color = 'orange'
        else:
            interpretacion = "Correlación significativa"
            color = 'red'
        
        ax.text(0.02, 0.98, interpretacion, transform=ax.transAxes, 
                verticalalignment='top', color=color, fontweight='bold',
                bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
        
        plt.tight_layout()
        return fig
    
    def grafico_secuencia(self, datos: List[float], titulo: str = "Secuencia de Números", 
                          max_puntos: int = 1000) -> plt.Figure:
        """
        Crea un gráfico de la secuencia de números generados
        
        Args:
            datos (List[float]): Secuencia de números pseudoaleatorios
            titulo (str): Título del gráfico
            max_puntos (int): Máximo número de puntos a mostrar
            
        Returns:
            plt.Figure: Figura del gráfico de secuencia
        """
        fig, ax = plt.subplots(figsize=self.fig_size)
        
        # Limitar puntos para visualización
        datos_plot = datos[:max_puntos]
        indices = list(range(len(datos_plot)))
        
        # Crear gráfico de línea
        ax.plot(indices, datos_plot, 'b-', alpha=0.7, linewidth=0.8)
        ax.scatter(indices, datos_plot, s=10, alpha=0.5, color='blue')
        
        # Configurar gráfico
        ax.set_xlabel('Índice')
        ax.set_ylabel('Valor')
        ax.set_title(titulo)
        ax.grid(True, alpha=0.3)
        
        # Líneas de referencia
        ax.axhline(y=0.5, color='red', linestyle='--', alpha=0.5, label='Media esperada (0.5)')
        ax.axhline(y=0, color='gray', linestyle='-', alpha=0.3)
        ax.axhline(y=1, color='gray', linestyle='-', alpha=0.3)
        
        ax.legend()
        plt.tight_layout()
        return fig
    
    def grafico_comparacion_algoritmos(self, algoritmos: List[str], seed: int, cantidad: int) -> plt.Figure:
        """
        Crea gráficos comparativos de múltiples algoritmos
        
        Args:
            algoritmos (List[str]): Lista de algoritmos a comparar
            seed (int): Semilla inicial
            cantidad (int): Cantidad de números a generar
            
        Returns:
            plt.Figure: Figura con múltiples subplots
        """
        comparador = ComparadorAlgoritmos()
        n_algoritmos = len(algoritmos)
        
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        axes = axes.flatten()
        
        for i, algoritmo in enumerate(algoritmos):
            if i >= 4:  # Máximo 4 algoritmos
                break
                
            try:
                datos = comparador.generar_datos(algoritmo, seed, cantidad)
                
                # Histograma
                axes[i].hist(datos, bins=20, alpha=0.7, color=f'C{i}', edgecolor='black')
                altura_esperada = len(datos) / 20
                axes[i].axhline(y=altura_esperada, color='red', linestyle='--', linewidth=2)
                
                axes[i].set_title(f'{algoritmo}')
                axes[i].set_xlabel('Valor')
                axes[i].set_ylabel('Frecuencia')
                axes[i].grid(True, alpha=0.3)
                
            except Exception as e:
                axes[i].text(0.5, 0.5, f'Error: {str(e)}', ha='center', va='center', 
                           transform=axes[i].transAxes)
                axes[i].set_title(f'{algoritmo} - Error')
        
        # Ocultar subplots no utilizados
        for i in range(len(algoritmos), 4):
            axes[i].set_visible(False)
        
        plt.suptitle(f'Comparación de Algoritmos (seed={seed}, n={cantidad})', fontsize=16)
        plt.tight_layout()
        return fig
    
    def grafico_pruebas_estadisticas(self, datos: List[float], titulo: str = "Pruebas Estadísticas") -> plt.Figure:
        """
        Crea un gráfico resumen de las pruebas estadísticas
        
        Args:
            datos (List[float]): Secuencia de números pseudoaleatorios
            titulo (str): Título del gráfico
            
        Returns:
            plt.Figure: Figura con resultados de pruebas
        """
        analizador = AnalizadorEstadistico(datos)
        analisis = analizador.analisis_completo()
        
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
        
        # Chi-cuadrado
        chi2 = analisis['chi_cuadrado']
        ax1.bar(['Observado', 'Esperado'], 
                [chi2['chi_cuadrado'], chi2['valor_critico']], 
                color=['blue', 'red'], alpha=0.7)
        ax1.set_title('Prueba Chi-cuadrado')
        ax1.set_ylabel('Valor')
        ax1.axhline(y=chi2['valor_critico'], color='red', linestyle='--', 
                   label=f'Crítico: {chi2["valor_critico"]:.2f}')
        ax1.legend()
        
        # Correlación serial
        corr = analisis['correlacion_serial']
        ax2.bar(['Correlación'], [abs(corr['correlacion'])], color='green', alpha=0.7)
        ax2.axhline(y=0.1, color='red', linestyle='--', label='Umbral: 0.1')
        ax2.set_title('Correlación Serial')
        ax2.set_ylabel('|Correlación|')
        ax2.legend()
        
        # Runs
        runs = analisis['runs']
        ax3.bar(['Observado', 'Esperado'], 
                [runs['runs_observados'], runs['runs_esperados']], 
                color=['blue', 'orange'], alpha=0.7)
        ax3.set_title('Prueba de Runs')
        ax3.set_ylabel('Número de Runs')
        
        # Kolmogorov-Smirnov
        ks = analisis['kolmogorov_smirnov']
        ax4.bar(['KS Statistic'], [ks['ks_statistic']], color='purple', alpha=0.7)
        ax4.axhline(y=ks['valor_critico'], color='red', linestyle='--', 
                   label=f'Crítico: {ks["valor_critico"]:.4f}')
        ax4.set_title('Kolmogorov-Smirnov')
        ax4.set_ylabel('Estadístico KS')
        ax4.legend()
        
        plt.suptitle(titulo, fontsize=16)
        plt.tight_layout()
        return fig
    
    def grafico_calidad_general(self, datos: List[float], titulo: str = "Evaluación de Calidad") -> plt.Figure:
        """
        Crea un gráfico de evaluación general de calidad
        
        Args:
            datos (List[float]): Secuencia de números pseudoaleatorios
            titulo (str): Título del gráfico
            
        Returns:
            plt.Figure: Figura de evaluación de calidad
        """
        analizador = AnalizadorEstadistico(datos)
        calidad = analizador.evaluar_calidad()
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        # Gráfico de barras de pruebas
        pruebas = ['Chi-cuadrado', 'Correlación', 'Runs', 'K-S']
        resultados = [
            calidad['detalles']['chi_cuadrado']['pasa_prueba'],
            calidad['detalles']['correlacion_serial']['pasa_prueba'],
            calidad['detalles']['runs']['pasa_prueba'],
            calidad['detalles']['kolmogorov_smirnov']['pasa_prueba']
        ]
        
        colores = ['green' if r else 'red' for r in resultados]
        ax1.bar(pruebas, [1 if r else 0 for r in resultados], color=colores, alpha=0.7)
        ax1.set_title('Resultados de Pruebas')
        ax1.set_ylabel('Pasa (1) / No Pasa (0)')
        ax1.set_ylim(0, 1.2)
        
        # Agregar etiquetas
        for i, (prueba, resultado) in enumerate(zip(pruebas, resultados)):
            ax1.text(i, 0.5, '✓' if resultado else '✗', ha='center', va='center', 
                    fontsize=20, color='white' if resultado else 'black')
        
        # Gráfico circular de puntuación
        puntuacion = calidad['puntuacion']
        ax2.pie([puntuacion, 100-puntuacion], labels=['Calidad', 'Deficiencia'], 
                colors=['lightgreen', 'lightcoral'], autopct='%1.1f%%', startangle=90)
        ax2.set_title(f'Puntuación General: {puntuacion:.1f}%')
        
        # Información adicional
        nivel = calidad['nivel']
        ax2.text(0, -1.3, f'Nivel: {nivel}', ha='center', va='center', 
                fontsize=14, fontweight='bold',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
        
        plt.suptitle(titulo, fontsize=16)
        plt.tight_layout()
        return fig


def ejemplo_visualizaciones():
    """
    Ejemplo de uso del visualizador
    """
    print("=== Ejemplo de visualizaciones ===")
    
    # Generar datos de ejemplo
    datos = generar_secuencia(12345, 1000)
    
    # Crear visualizador
    visualizador = Visualizador()
    
    # Crear visualizaciones
    fig1 = visualizador.histograma_distribucion(datos, "Mersenne Twister - Distribución")
    fig2 = visualizador.scatter_correlacion_serial(datos, "Mersenne Twister - Correlación")
    fig3 = visualizador.grafico_secuencia(datos[:100], "Primeros 100 números")
    fig4 = visualizador.grafico_pruebas_estadisticas(datos)
    fig5 = visualizador.grafico_calidad_general(datos)
    
    # Mostrar gráficos
    plt.show()
    
    print("Visualizaciones creadas exitosamente!")


if __name__ == "__main__":
    ejemplo_visualizaciones()
