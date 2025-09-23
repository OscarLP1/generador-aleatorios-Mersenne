"""
Implementación del algoritmo Mersenne Twister MT19937
Generador de números pseudoaleatorios de período largo

Desarrollado por: Makoto Matsumoto y Takuji Nishimura (1997)
Implementación: Python 3.x

Características:
- Período: 2^19937 - 1 (aproximadamente 4.3 × 10^6001)
- Estado interno: 624 números de 32 bits
- Excelente distribución estadística
- Eficiente computacionalmente
"""

import time
import random


class MersenneTwister:
    """
    Implementación del algoritmo Mersenne Twister MT19937
    """
    
    # Parámetros del algoritmo MT19937
    W = 32          # Tamaño de palabra
    N = 624         # Grado de recurrencia
    M = 397         # Punto medio
    R = 31          # Separación de bits
    A = 0x9908B0DF  # Coeficiente de la matriz
    
    # Parámetros de tempering
    U = 11
    D = 0xFFFFFFFF
    S = 7
    B = 0x9D2C5680
    T = 15
    C = 0xEFC60000
    L = 18
    
    # Máscaras para extraer bits
    LOWER_MASK = (1 << R) - 1  # Máscara para los R bits inferiores
    UPPER_MASK = (~LOWER_MASK) & 0xFFFFFFFF  # Máscara para los bits superiores
    
    def __init__(self, seed=None):
        """
        Inicializa el generador Mersenne Twister
        
        Args:
            seed (int): Semilla inicial. Si es None, usa tiempo actual
        """
        self.mt = [0] * self.N  # Array de estado
        self.index = self.N + 1  # Índice actual
        
        if seed is None:
            seed = int(time.time() * 1000000) % (2**32)
        
        self.seed_mt(seed)
    
    def seed_mt(self, seed):
        """
        Inicializa el array de estado con la semilla
        
        Args:
            seed (int): Semilla inicial
        """
        self.mt[0] = seed & 0xFFFFFFFF
        
        for i in range(1, self.N):
            # Fórmula de inicialización: Xi = f * (Xi-1 ^ (Xi-1 >> (w-2))) + i
            temp = self.mt[i-1] ^ (self.mt[i-1] >> (self.W - 2))
            self.mt[i] = (1812433253 * temp + i) & 0xFFFFFFFF
    
    def extract_number(self):
        """
        Extrae el siguiente número pseudoaleatorio
        
        Returns:
            int: Número pseudoaleatorio de 32 bits
        """
        if self.index >= self.N:
            self.twist()
        
        y = self.mt[self.index]
        self.index += 1
        
        # Aplicar transformación de tempering
        y = y ^ ((y >> self.U) & self.D)
        y = y ^ ((y << self.S) & self.B)
        y = y ^ ((y << self.T) & self.C)
        y = y ^ (y >> self.L)
        
        return y & 0xFFFFFFFF
    
    def twist(self):
        """
        Función de mezcla principal del algoritmo
        Genera los siguientes N números del estado
        """
        for i in range(self.N):
            # Combinar bits superiores e inferiores
            x = (self.mt[i] & self.UPPER_MASK) + (self.mt[(i + 1) % self.N] & self.LOWER_MASK)
            xA = x >> 1
            
            # Aplicar matriz A si el bit menos significativo es 1
            if x % 2 != 0:
                xA = xA ^ self.A
            
            self.mt[i] = self.mt[(i + self.M) % self.N] ^ xA
        
        self.index = 0
    
    def random(self):
        """
        Genera un número pseudoaleatorio en el rango [0, 1)
        
        Returns:
            float: Número pseudoaleatorio entre 0 y 1
        """
        return self.extract_number() / (2**32)
    
    def randint(self, a, b):
        """
        Genera un entero pseudoaleatorio en el rango [a, b]
        
        Args:
            a (int): Límite inferior
            b (int): Límite superior
            
        Returns:
            int: Entero pseudoaleatorio entre a y b (inclusive)
        """
        return a + int(self.random() * (b - a + 1))
    
    def get_state_info(self):
        """
        Obtiene información sobre el estado actual del generador
        
        Returns:
            dict: Información del estado
        """
        return {
            'index': self.index,
            'period': 2**19937 - 1,
            'state_size': self.N,
            'current_state': self.mt[self.index % self.N] if self.index < self.N else None
        }


def generar_secuencia(seed, cantidad):
    """
    Función de conveniencia para generar una secuencia de números
    
    Args:
        seed (int): Semilla inicial
        cantidad (int): Cantidad de números a generar
        
    Returns:
        list: Lista de números pseudoaleatorios normalizados
    """
    mt = MersenneTwister(seed)
    return [mt.random() for _ in range(cantidad)]


def ejemplo_uso():
    """
    Ejemplo de uso del generador Mersenne Twister
    """
    print("=== Ejemplo de uso del Mersenne Twister ===")
    
    # Crear generador con semilla
    mt = MersenneTwister(12345)
    
    # Generar algunos números
    print("Primeros 10 números pseudoaleatorios:")
    for i in range(10):
        print(f"X{i}: {mt.random():.6f}")
    
    # Información del estado
    info = mt.get_state_info()
    print(f"\nInformación del estado:")
    print(f"Índice actual: {info['index']}")
    print(f"Período: {info['period']}")
    print(f"Tamaño del estado: {info['state_size']}")


if __name__ == "__main__":
    ejemplo_uso()
