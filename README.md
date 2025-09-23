# Generador de Números Pseudoaleatorios - Mersenne Twister MT19937

Un programa completo en Python para generar números pseudoaleatorios utilizando el algoritmo Mersenne Twister MT19937, con interfaz gráfica moderna, análisis estadístico avanzado y visualizaciones.

## Características Principales

- Algoritmo Mersenne Twister MT19937 - Implementación completa y fiel al estándar
- Interfaz gráfica moderna - Desarrollada con tkinter y componentes ttk
- Análisis estadístico completo - Pruebas de calidad estadística avanzadas
- Visualizaciones interactivas - Gráficos con matplotlib para análisis visual
- Comparación de algoritmos - Compara con otros métodos de generación
- Exportación de datos - Guarda resultados en formato CSV

## Algoritmo Mersenne Twister

### Características Técnicas
- Período: 2^19937 - 1 (aproximadamente 4.3 × 10^6001)
- Estado interno: 624 números de 32 bits (2.5 KB)
- Calidad: Excelente distribución estadística
- Velocidad: Alta eficiencia computacional
- Desarrollado por: Makoto Matsumoto y Takuji Nishimura (1997)

### Parámetros del Algoritmo
- w: 32 (tamaño de palabra)
- n: 624 (grado de recurrencia)
- m: 397 (punto medio)
- r: 31 (separación de bits)
- a: 0x9908B0DF (coeficiente de la matriz)

## Estructura del Proyecto

```
generador-aleatorios-Mersenne/
├── main.py              # Interfaz gráfica principal
├── mersenne_twister.py  # Implementación del algoritmo MT19937
├── estadisticas.py      # Módulo de análisis estadístico
├── comparador.py         # Comparación con otros algoritmos
├── visualizador.py      # Gráficos y visualizaciones
├── requirements.txt     # Dependencias del proyecto
├── README.md           # Documentación del proyecto
└── .gitignore          # Archivos excluidos del control de versiones
```

## Instalación y Uso

### Requisitos
- Python 3.7 o superior
- Las dependencias listadas en requirements.txt

### Instalación
```bash
# Clonar el repositorio
git clone https://github.com/OscarLP1/generador-aleatorios-Mersenne.git
cd generador-aleatorios-Mersenne

# Instalar dependencias
pip install -r requirements.txt
```

### Ejecución
```bash
python main.py
```

## Interfaz Gráfica

### Panel de Controles
- Semilla inicial: Ingrese un número entero o use semilla aleatoria del sistema
- Cantidad de números: Especifique cuántos números generar
- Botones de control:
  - Generar: Ejecuta el algoritmo Mersenne Twister
  - Limpiar: Borra todos los resultados
  - Ejemplo: Carga configuración de ejemplo
  - Comparar: Compara con otros algoritmos
  - Estadísticas: Muestra análisis estadístico detallado
  - Gráficos: Abre visualizaciones interactivas

### Panel de Resultados
- Tabla de datos: Muestra índice, valor generado (Xi) y valor normalizado (ri)
- Exportación: Guarda resultados en CSV o copia al portapapeles
- Límite de visualización: Muestra hasta 1000 resultados en la tabla

### Panel de Información
- Información del algoritmo: Detalles técnicos del Mersenne Twister
- Estadísticas en tiempo real: Actualizadas después de cada generación
- Estado del generador: Información sobre el estado interno

## Análisis Estadístico

### Pruebas Implementadas
1. Chi-cuadrado: Prueba de uniformidad en intervalos
2. Correlación serial: Detecta dependencias entre números consecutivos
3. Prueba de runs: Analiza patrones en la secuencia
4. Kolmogorov-Smirnov: Prueba de uniformidad continua

### Métricas de Calidad
- Puntuación general: Porcentaje de pruebas pasadas
- Nivel de calidad: Excelente, Buena, Aceptable, o Deficiente
- Estadísticas básicas: Promedio, varianza, desviación estándar, etc.

## Visualizaciones

### Gráficos Disponibles
1. Histograma de distribución: Muestra frecuencia de valores en intervalos
2. Scatter plot de correlación: Analiza dependencias seriales
3. Gráfico de secuencia: Muestra la secuencia de números generados
4. Gráfico de pruebas estadísticas: Resumen visual de todas las pruebas

### Características de Visualización
- Interfaz con pestañas: Organiza múltiples gráficos
- Gráficos interactivos: Zoom, pan y herramientas de matplotlib
- Colores informativos: Verde para buenos resultados, rojo para problemas
- Líneas de referencia: Muestran valores esperados teóricamente

## Comparación de Algoritmos

### Algoritmos Incluidos
1. Mersenne Twister MT19937: El algoritmo principal
2. Congruencial Multiplicativo: Para comparación histórica
3. Congruencial Lineal: Método clásico
4. Python Random: Generador nativo de Python

### Métricas de Comparación
- Calidad estadística: Puntuación en pruebas estadísticas
- Velocidad de generación: Números generados por segundo
- Tiempo de ejecución: Tiempo total para generar la secuencia
- Análisis detallado: Comparación lado a lado

## Funcionalidades Avanzadas

### Exportación de Datos
- Formato CSV: Compatible con Excel y otros programas
- Copiar al portapapeles: Para pegar en otros documentos
- Formato estructurado: Incluye índice, valor generado y normalizado

### Manejo de Errores
- Validación de entrada: Verifica parámetros antes de ejecutar
- Mensajes informativos: Explica errores y sugiere soluciones
- Confirmaciones: Pregunta antes de operaciones que pueden tomar tiempo

### Optimizaciones
- Generación en hilos: No bloquea la interfaz durante generación
- Límites de visualización: Evita problemas de memoria con grandes secuencias
- Caché de resultados: Mantiene datos para análisis posteriores

## Ejemplos de Uso

### Ejemplo Básico
```python
from mersenne_twister import MersenneTwister

# Crear generador con semilla
mt = MersenneTwister(12345)

# Generar números
for i in range(10):
    print(f"Número {i+1}: {mt.random():.6f}")
```

### Análisis Estadístico
```python
from estadisticas import AnalizadorEstadistico
from mersenne_twister import generar_secuencia

# Generar datos
datos = generar_secuencia(12345, 1000)

# Analizar
analizador = AnalizadorEstadistico(datos)
calidad = analizador.evaluar_calidad()

print(f"Calidad: {calidad['nivel']} ({calidad['puntuacion']:.1f}%)")
```

### Comparación de Algoritmos
```python
from comparador import ComparadorAlgoritmos

comparador = ComparadorAlgoritmos()
resultado = comparador.comparar_todos(12345, 1000)

print(f"Mejor calidad: {resultado['mejor_calidad']}")
print(f"Más rápido: {resultado['mas_rapido']}")
```

## Pruebas de Calidad

### Interpretación de Resultados
- 90-100%: Excelente calidad, pasa todas las pruebas
- 75-89%: Buena calidad, pasa la mayoría de pruebas
- 50-74%: Calidad aceptable, pasa algunas pruebas
- 0-49%: Calidad deficiente, no cumple estándares

### Pruebas Específicas
- Chi-cuadrado: Debe estar por debajo del valor crítico
- Correlación serial: Debe ser cercana a 0 (independencia)
- Runs: Número de rachas debe estar cerca del esperado
- K-S: Estadístico debe estar por debajo del valor crítico

## Aspectos Educativos

### Conceptos Cubiertos
- Algoritmos de generación pseudoaleatoria: Teoría y práctica
- Análisis estadístico: Pruebas de calidad y uniformidad
- Visualización de datos: Gráficos informativos y análisis visual
- Comparación de métodos: Evaluación objetiva de algoritmos

### Aplicaciones Prácticas
- Simulaciones Monte Carlo: Generación de números para simulaciones
- Criptografía: Generación de claves y números aleatorios seguros
- Juegos: Generación de eventos aleatorios en videojuegos
- Investigación: Análisis estadístico de generadores

## Solución de Problemas

### Problemas Comunes
1. Error de dependencias: Instalar requirements.txt
2. Memoria insuficiente: Reducir cantidad de números generados
3. Gráficos no se muestran: Verificar instalación de matplotlib
4. Interfaz lenta: Usar cantidades menores para pruebas

### Rendimiento
- Hasta 10,000 números: Generación instantánea
- 10,000-100,000 números: Generación rápida (< 1 segundo)
- Más de 100,000 números: Puede requerir confirmación del usuario

## Licencia

Este proyecto es de código abierto y está disponible para uso educativo y de investigación.

## Contribuciones

Las contribuciones son bienvenidas. Por favor:
1. Fork el proyecto
2. Crea una rama para tu feature
3. Commit tus cambios
4. Push a la rama
5. Abre un Pull Request

## Soporte

Para preguntas o problemas:
- Revisar la documentación en el código
- Verificar los ejemplos incluidos
- Consultar la literatura sobre Mersenne Twister

---

Desarrollado para el aprendizaje y la investigación en generación de números pseudoaleatorios
