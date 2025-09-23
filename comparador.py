"""
Módulo comparador de algoritmos de generación de números pseudoaleatorios
Compara diferentes métodos y evalúa su calidad estadística
"""

import time
import random
import math
from typing import List, Dict, Tuple
from mersenne_twister import MersenneTwister, generar_secuencia
from estadisticas import AnalizadorEstadistico, comparar_generadores


class GeneradorCongruencial:
    """
    Implementación del algoritmo congruencial multiplicativo
    Para comparación con Mersenne Twister
    """
    
    def __init__(self, seed: int, a: int = 16807, m: int = 2**31 - 1):
        """
        Inicializa el generador congruencial
        
        Args:
            seed (int): Semilla inicial
            a (int): Multiplicador
            m (int): Módulo
        """
        self.seed = seed
        self.a = a
        self.m = m
        self.x = seed
    
    def random(self) -> float:
        """
        Genera el siguiente número pseudoaleatorio
        
        Returns:
            float: Número entre 0 y 1
        """
        self.x = (self.a * self.x) % self.m
        return self.x / self.m
    
    def generar_secuencia(self, cantidad: int) -> List[float]:
        """
        Genera una secuencia de números pseudoaleatorios
        
        Args:
            cantidad (int): Cantidad de números a generar
            
        Returns:
            List[float]: Secuencia de números
        """
        return [self.random() for _ in range(cantidad)]


class GeneradorLinealCongruencial:
    """
    Implementación del algoritmo congruencial lineal
    """
    
    def __init__(self, seed: int, a: int = 1664525, c: int = 1013904223, m: int = 2**32):
        """
        Inicializa el generador congruencial lineal
        
        Args:
            seed (int): Semilla inicial
            a (int): Multiplicador
            c (int): Incremento
            m (int): Módulo
        """
        self.seed = seed
        self.a = a
        self.c = c
        self.m = m
        self.x = seed
    
    def random(self) -> float:
        """
        Genera el siguiente número pseudoaleatorio
        
        Returns:
            float: Número entre 0 y 1
        """
        self.x = (self.a * self.x + self.c) % self.m
        return self.x / self.m
    
    def generar_secuencia(self, cantidad: int) -> List[float]:
        """
        Genera una secuencia de números pseudoaleatorios
        
        Args:
            cantidad (int): Cantidad de números a generar
            
        Returns:
            List[float]: Secuencia de números
        """
        return [self.random() for _ in range(cantidad)]


class ComparadorAlgoritmos:
    """
    Clase para comparar diferentes algoritmos de generación pseudoaleatoria
    """
    
    def __init__(self):
        """
        Inicializa el comparador
        """
        self.algoritmos = {
            'Mersenne Twister': MersenneTwister,
            'Congruencial Multiplicativo': GeneradorCongruencial,
            'Congruencial Lineal': GeneradorLinealCongruencial,
            'Python Random': None  # Usaremos random.random() directamente
        }
    
    def generar_datos(self, algoritmo: str, seed: int, cantidad: int) -> List[float]:
        """
        Genera datos usando el algoritmo especificado
        
        Args:
            algoritmo (str): Nombre del algoritmo
            seed (int): Semilla inicial
            cantidad (int): Cantidad de números a generar
            
        Returns:
            List[float]: Secuencia de números pseudoaleatorios
        """
        if algoritmo == 'Python Random':
            # Usar el generador de Python
            random.seed(seed)
            return [random.random() for _ in range(cantidad)]
        elif algoritmo == 'Mersenne Twister':
            return generar_secuencia(seed, cantidad)
        elif algoritmo == 'Congruencial Multiplicativo':
            gen = GeneradorCongruencial(seed)
            return gen.generar_secuencia(cantidad)
        elif algoritmo == 'Congruencial Lineal':
            gen = GeneradorLinealCongruencial(seed)
            return gen.generar_secuencia(cantidad)
        else:
            raise ValueError(f"Algoritmo no reconocido: {algoritmo}")
    
    def medir_rendimiento(self, algoritmo: str, seed: int, cantidad: int) -> Dict[str, float]:
        """
        Mide el rendimiento de un algoritmo
        
        Args:
            algoritmo (str): Nombre del algoritmo
            seed (int): Semilla inicial
            cantidad (int): Cantidad de números a generar
            
        Returns:
            Dict[str, float]: Métricas de rendimiento
        """
        # Medir tiempo de generación
        inicio = time.time()
        datos = self.generar_datos(algoritmo, seed, cantidad)
        tiempo_total = time.time() - inicio
        
        # Calcular velocidad
        velocidad = cantidad / tiempo_total if tiempo_total > 0 else 0
        
        return {
            'tiempo_total': tiempo_total,
            'velocidad_numeros_por_segundo': velocidad,
            'tiempo_por_numero': tiempo_total / cantidad if cantidad > 0 else 0
        }
    
    def analizar_algoritmo(self, algoritmo: str, seed: int, cantidad: int) -> Dict[str, any]:
        """
        Analiza un algoritmo específico
        
        Args:
            algoritmo (str): Nombre del algoritmo
            seed (int): Semilla inicial
            cantidad (int): Cantidad de números a generar
            
        Returns:
            Dict[str, any]: Análisis completo del algoritmo
        """
        # Generar datos
        datos = self.generar_datos(algoritmo, seed, cantidad)
        
        # Medir rendimiento
        rendimiento = self.medir_rendimiento(algoritmo, seed, cantidad)
        
        # Análisis estadístico
        analizador = AnalizadorEstadistico(datos)
        calidad = analizador.evaluar_calidad()
        
        return {
            'algoritmo': algoritmo,
            'semilla': seed,
            'cantidad': cantidad,
            'rendimiento': rendimiento,
            'calidad': calidad,
            'datos': datos[:10]  # Solo los primeros 10 para mostrar
        }
    
    def comparar_todos(self, seed: int, cantidad: int) -> Dict[str, any]:
        """
        Compara todos los algoritmos disponibles
        
        Args:
            seed (int): Semilla inicial
            cantidad (int): Cantidad de números a generar
            
        Returns:
            Dict[str, any]: Comparación completa
        """
        resultados = {}
        
        for algoritmo in self.algoritmos.keys():
            try:
                resultados[algoritmo] = self.analizar_algoritmo(algoritmo, seed, cantidad)
            except Exception as e:
                resultados[algoritmo] = {'error': str(e)}
        
        # Encontrar el mejor algoritmo por calidad
        mejor_calidad = None
        mejor_puntuacion = -1
        
        for nombre, resultado in resultados.items():
            if 'error' not in resultado and resultado['calidad']['puntuacion'] > mejor_puntuacion:
                mejor_puntuacion = resultado['calidad']['puntuacion']
                mejor_calidad = nombre
        
        # Encontrar el más rápido
        mas_rapido = None
        mejor_velocidad = 0
        
        for nombre, resultado in resultados.items():
            if 'error' not in resultado and resultado['rendimiento']['velocidad_numeros_por_segundo'] > mejor_velocidad:
                mejor_velocidad = resultado['rendimiento']['velocidad_numeros_por_segundo']
                mas_rapido = nombre
        
        return {
            'resultados': resultados,
            'mejor_calidad': mejor_calidad,
            'mejor_puntuacion': mejor_puntuacion,
            'mas_rapido': mas_rapido,
            'mejor_velocidad': mejor_velocidad,
            'parametros': {
                'seed': seed,
                'cantidad': cantidad
            }
        }
    
    def generar_reporte(self, comparacion: Dict[str, any]) -> str:
        """
        Genera un reporte textual de la comparación
        
        Args:
            comparacion (Dict[str, any]): Resultados de la comparación
            
        Returns:
            str: Reporte formateado
        """
        reporte = []
        reporte.append("=" * 60)
        reporte.append("REPORTE DE COMPARACIÓN DE ALGORITMOS")
        reporte.append("=" * 60)
        reporte.append(f"Semilla: {comparacion['parametros']['seed']}")
        reporte.append(f"Cantidad de números: {comparacion['parametros']['cantidad']}")
        reporte.append("")
        
        # Resumen
        reporte.append("RESUMEN:")
        reporte.append(f"  Mejor calidad: {comparacion['mejor_calidad']} ({comparacion['mejor_puntuacion']:.1f}%)")
        reporte.append(f"  Más rápido: {comparacion['mas_rapido']} ({comparacion['mejor_velocidad']:.0f} números/seg)")
        reporte.append("")
        
        # Detalles por algoritmo
        reporte.append("DETALLES POR ALGORITMO:")
        reporte.append("-" * 40)
        
        for nombre, resultado in comparacion['resultados'].items():
            if 'error' in resultado:
                reporte.append(f"{nombre}: ERROR - {resultado['error']}")
                continue
            
            calidad = resultado['calidad']
            rendimiento = resultado['rendimiento']
            
            reporte.append(f"{nombre}:")
            reporte.append(f"  Calidad: {calidad['nivel']} ({calidad['puntuacion']:.1f}%)")
            reporte.append(f"  Velocidad: {rendimiento['velocidad_numeros_por_segundo']:.0f} números/seg")
            reporte.append(f"  Tiempo total: {rendimiento['tiempo_total']:.4f} seg")
            reporte.append(f"  Pruebas pasadas: {calidad['pruebas_pasadas']}/{calidad['total_pruebas']}")
            reporte.append("")
        
        return "\n".join(reporte)


def ejemplo_comparacion():
    """
    Ejemplo de uso del comparador
    """
    print("=== Ejemplo de comparación de algoritmos ===")
    
    # Crear comparador
    comparador = ComparadorAlgoritmos()
    
    # Comparar todos los algoritmos
    resultado = comparador.comparar_todos(12345, 1000)
    
    # Generar reporte
    reporte = comparador.generar_reporte(resultado)
    print(reporte)


def comparar_dos_algoritmos(algoritmo1: str, algoritmo2: str, seed: int, cantidad: int):
    """
    Compara específicamente dos algoritmos
    
    Args:
        algoritmo1 (str): Primer algoritmo
        algoritmo2 (str): Segundo algoritmo
        seed (int): Semilla inicial
        cantidad (int): Cantidad de números a generar
    """
    comparador = ComparadorAlgoritmos()
    
    # Generar datos para ambos algoritmos
    datos1 = comparador.generar_datos(algoritmo1, seed, cantidad)
    datos2 = comparador.generar_datos(algoritmo2, seed, cantidad)
    
    # Comparar
    comparacion = comparar_generadores(datos1, algoritmo1, datos2, algoritmo2)
    
    print(f"Comparación entre {algoritmo1} y {algoritmo2}:")
    print(f"Semilla: {seed}, Cantidad: {cantidad}")
    print(f"Mejor puntuación: {comparacion['comparacion']['mejor_puntuacion']}")
    print(f"Diferencia: {comparacion['comparacion']['diferencia_puntuacion']:.1f}%")


if __name__ == "__main__":
    ejemplo_comparacion()
    
    print("\n" + "="*50)
    print("Comparación específica:")
    comparar_dos_algoritmos('Mersenne Twister', 'Congruencial Multiplicativo', 12345, 1000)
