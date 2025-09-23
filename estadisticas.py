"""
Módulo de análisis estadístico para números pseudoaleatorios
Implementa pruebas de calidad estadística para evaluar generadores
"""

import math
import statistics
from typing import List, Dict, Tuple
import numpy as np
from scipy import stats


class AnalizadorEstadistico:
    """
    Clase para realizar análisis estadístico de secuencias pseudoaleatorias
    """
    
    def __init__(self, datos: List[float]):
        """
        Inicializa el analizador con una secuencia de datos
        
        Args:
            datos (List[float]): Secuencia de números pseudoaleatorios
        """
        # Validar y convertir datos a float
        datos_validos = []
        for dato in datos:
            try:
                datos_validos.append(float(dato))
            except (ValueError, TypeError):
                continue
        
        self.datos = datos_validos
        self.n = len(datos_validos)
    
    def estadisticas_basicas(self) -> Dict[str, float]:
        """
        Calcula estadísticas básicas de la secuencia
        
        Returns:
            Dict[str, float]: Diccionario con estadísticas básicas
        """
        if not self.datos:
            return {}
        
        return {
            'cantidad': self.n,
            'promedio': statistics.mean(self.datos),
            'mediana': statistics.median(self.datos),
            'moda': statistics.mode(self.datos) if len(set(self.datos)) < len(self.datos) else None,
            'varianza': statistics.variance(self.datos),
            'desviacion_estandar': statistics.stdev(self.datos),
            'minimo': min(self.datos),
            'maximo': max(self.datos),
            'rango': max(self.datos) - min(self.datos)
        }
    
    def prueba_uniformidad_chi_cuadrado(self, intervalos: int = 10) -> Dict[str, float]:
        """
        Prueba de Chi-cuadrado para uniformidad
        
        Args:
            intervalos (int): Número de intervalos para la prueba
            
        Returns:
            Dict[str, float]: Resultados de la prueba Chi-cuadrado
        """
        # Crear intervalos
        intervalo_size = 1.0 / intervalos
        frecuencias_observadas = [0] * intervalos
        
        # Contar frecuencias en cada intervalo
        for valor in self.datos:
            indice = min(int(valor / intervalo_size), intervalos - 1)
            frecuencias_observadas[indice] += 1
        
        # Frecuencias esperadas (uniforme)
        frecuencia_esperada = self.n / intervalos
        
        # Calcular Chi-cuadrado
        chi_cuadrado = sum(
            (obs - frecuencia_esperada) ** 2 / frecuencia_esperada
            for obs in frecuencias_observadas
        )
        
        # Grados de libertad
        df = intervalos - 1
        
        # Valor crítico (α = 0.05)
        valor_critico = stats.chi2.ppf(0.95, df)
        
        # Valor p
        p_valor = 1 - stats.chi2.cdf(chi_cuadrado, df)
        
        return {
            'chi_cuadrado': chi_cuadrado,
            'grados_libertad': df,
            'valor_critico': valor_critico,
            'p_valor': p_valor,
            'pasa_prueba': chi_cuadrado < valor_critico,
            'frecuencias_observadas': frecuencias_observadas,
            'frecuencia_esperada': frecuencia_esperada
        }
    
    def prueba_correlacion_serial(self, lag: int = 1) -> Dict[str, float]:
        """
        Prueba de correlación serial para detectar dependencias
        
        Args:
            lag (int): Desfase para la correlación
            
        Returns:
            Dict[str, float]: Resultados de la correlación serial
        """
        if self.n <= lag:
            return {'error': 'Secuencia demasiado corta para el lag especificado'}
        
        # Calcular correlación serial
        datos_lag = self.datos[:-lag]
        datos_original = self.datos[lag:]
        
        correlacion = np.corrcoef(datos_original, datos_lag)[0, 1]
        
        # Estadístico Z para normalidad
        z_score = correlacion * math.sqrt(self.n - lag)
        
        # Valor p (aproximación normal)
        p_valor = 2 * (1 - stats.norm.cdf(abs(z_score)))
        
        return {
            'correlacion': correlacion,
            'z_score': z_score,
            'p_valor': p_valor,
            'pasa_prueba': abs(z_score) < 1.96,  # α = 0.05
            'lag': lag
        }
    
    def prueba_runs(self) -> Dict[str, float]:
        """
        Prueba de runs (rachas) para detectar patrones
        
        Returns:
            Dict[str, float]: Resultados de la prueba de runs
        """
        if not self.datos:
            return {'error': 'No hay datos para analizar'}
        
        # Convertir a secuencia de runs (0 si < mediana, 1 si >= mediana)
        mediana = statistics.median(self.datos)
        secuencia_runs = [1 if x >= mediana else 0 for x in self.datos]
        
        # Contar runs
        runs = 1
        for i in range(1, len(secuencia_runs)):
            if secuencia_runs[i] != secuencia_runs[i-1]:
                runs += 1
        
        # Contar unos y ceros
        n1 = sum(secuencia_runs)
        n2 = len(secuencia_runs) - n1
        
        if n1 == 0 or n2 == 0:
            return {'error': 'No se puede realizar la prueba de runs'}
        
        # Estadístico esperado y varianza
        runs_esperado = (2 * n1 * n2) / (n1 + n2) + 1
        varianza_runs = (2 * n1 * n2 * (2 * n1 * n2 - n1 - n2)) / ((n1 + n2) ** 2 * (n1 + n2 - 1))
        
        # Estadístico Z
        z_score = (runs - runs_esperado) / math.sqrt(varianza_runs)
        
        # Valor p
        p_valor = 2 * (1 - stats.norm.cdf(abs(z_score)))
        
        return {
            'runs_observados': runs,
            'runs_esperados': runs_esperado,
            'varianza_runs': varianza_runs,
            'z_score': z_score,
            'p_valor': p_valor,
            'pasa_prueba': abs(z_score) < 1.96,
            'n1': n1,
            'n2': n2
        }
    
    def prueba_kolmogorov_smirnov(self) -> Dict[str, float]:
        """
        Prueba de Kolmogorov-Smirnov para uniformidad
        
        Returns:
            Dict[str, float]: Resultados de la prueba KS
        """
        # Estadístico KS
        datos_ordenados = sorted(self.datos)
        n = len(datos_ordenados)
        
        d_plus = max((i + 1) / n - datos_ordenados[i] for i in range(n))
        d_minus = max(datos_ordenados[i] - i / n for i in range(n))
        ks_statistic = max(d_plus, d_minus)
        
        # Valor crítico aproximado
        valor_critico = 1.36 / math.sqrt(n)  # α = 0.05
        
        # Valor p aproximado
        p_valor = 2 * math.exp(-2 * (ks_statistic * math.sqrt(n)) ** 2)
        
        return {
            'ks_statistic': ks_statistic,
            'valor_critico': valor_critico,
            'p_valor': p_valor,
            'pasa_prueba': ks_statistic < valor_critico,
            'd_plus': d_plus,
            'd_minus': d_minus
        }
    
    def analisis_completo(self) -> Dict[str, any]:
        """
        Realiza un análisis estadístico completo
        
        Returns:
            Dict[str, any]: Resultados completos del análisis
        """
        return {
            'estadisticas_basicas': self.estadisticas_basicas(),
            'chi_cuadrado': self.prueba_uniformidad_chi_cuadrado(),
            'correlacion_serial': self.prueba_correlacion_serial(),
            'runs': self.prueba_runs(),
            'kolmogorov_smirnov': self.prueba_kolmogorov_smirnov()
        }
    
    def evaluar_calidad(self) -> Dict[str, any]:
        """
        Evalúa la calidad general de la secuencia
        
        Returns:
            Dict[str, any]: Evaluación de calidad
        """
        analisis = self.analisis_completo()
        
        # Contar pruebas que pasan
        pruebas = [
            analisis['chi_cuadrado']['pasa_prueba'],
            analisis['correlacion_serial']['pasa_prueba'],
            analisis['runs']['pasa_prueba'],
            analisis['kolmogorov_smirnov']['pasa_prueba']
        ]
        
        pruebas_pasadas = sum(pruebas)
        total_pruebas = len(pruebas)
        
        # Calcular puntuación de calidad
        puntuacion = (pruebas_pasadas / total_pruebas) * 100
        
        # Determinar nivel de calidad
        if puntuacion >= 90:
            nivel = "Excelente"
        elif puntuacion >= 75:
            nivel = "Buena"
        elif puntuacion >= 50:
            nivel = "Aceptable"
        else:
            nivel = "Deficiente"
        
        return {
            'puntuacion': puntuacion,
            'nivel': nivel,
            'pruebas_pasadas': pruebas_pasadas,
            'total_pruebas': total_pruebas,
            'detalles': analisis
        }


def comparar_generadores(datos1: List[float], nombre1: str, 
                        datos2: List[float], nombre2: str) -> Dict[str, any]:
    """
    Compara dos generadores de números pseudoaleatorios
    
    Args:
        datos1 (List[float]): Primera secuencia
        nombre1 (str): Nombre del primer generador
        datos2 (List[float]): Segunda secuencia
        nombre2 (str): Nombre del segundo generador
        
    Returns:
        Dict[str, any]: Comparación entre generadores
    """
    analizador1 = AnalizadorEstadistico(datos1)
    analizador2 = AnalizadorEstadistico(datos2)
    
    calidad1 = analizador1.evaluar_calidad()
    calidad2 = analizador2.evaluar_calidad()
    
    return {
        'generador1': {
            'nombre': nombre1,
            'calidad': calidad1
        },
        'generador2': {
            'nombre': nombre2,
            'calidad': calidad2
        },
        'comparacion': {
            'mejor_puntuacion': nombre1 if calidad1['puntuacion'] > calidad2['puntuacion'] else nombre2,
            'diferencia_puntuacion': abs(calidad1['puntuacion'] - calidad2['puntuacion'])
        }
    }


def ejemplo_analisis():
    """
    Ejemplo de uso del analizador estadístico
    """
    print("=== Ejemplo de análisis estadístico ===")
    
    # Generar datos de ejemplo
    from mersenne_twister import generar_secuencia
    datos = generar_secuencia(12345, 1000)
    
    # Crear analizador
    analizador = AnalizadorEstadistico(datos)
    
    # Análisis completo
    resultado = analizador.analisis_completo()
    
    print("Estadísticas básicas:")
    for clave, valor in resultado['estadisticas_basicas'].items():
        print(f"  {clave}: {valor:.6f}" if isinstance(valor, float) else f"  {clave}: {valor}")
    
    print(f"\nPrueba Chi-cuadrado: {'✓ Pasa' if resultado['chi_cuadrado']['pasa_prueba'] else '✗ No pasa'}")
    print(f"Correlación serial: {'✓ Pasa' if resultado['correlacion_serial']['pasa_prueba'] else '✗ No pasa'}")
    print(f"Prueba de runs: {'✓ Pasa' if resultado['runs']['pasa_prueba'] else '✗ No pasa'}")
    print(f"Kolmogorov-Smirnov: {'✓ Pasa' if resultado['kolmogorov_smirnov']['pasa_prueba'] else '✗ No pasa'}")
    
    # Evaluación de calidad
    calidad = analizador.evaluar_calidad()
    print(f"\nCalidad general: {calidad['nivel']} ({calidad['puntuacion']:.1f}%)")


if __name__ == "__main__":
    ejemplo_analisis()
