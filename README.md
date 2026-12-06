# Generador de números pseudoaleatorios MT19937

Aplicación educativa en Python para generar secuencias con una implementación de Mersenne Twister MT19937, explorar pruebas estadísticas y comparar varios generadores desde una interfaz de escritorio.

## Vista general

La aplicación conecta la interfaz Tkinter con el generador, el analizador estadístico y los módulos de comparación y gráficos:

```mermaid
flowchart LR
    U[Usuario] --> UI[Interfaz Tkinter<br/>main.py]
    UI --> MT[Generador MT19937<br/>mersenne_twister.py]
    UI --> ST[Análisis estadístico<br/>estadisticas.py]
    UI --> CO[Comparación de generadores<br/>comparador.py]
    UI --> VI[Visualizaciones<br/>visualizador.py]
    CO --> MT
    CO --> ST
    VI --> ST
    VI --> CO
```

> **Captura de la aplicación:** añade una imagen real de la interfaz en `docs/assets/interfaz.png` y enlázala aquí cuando esté disponible.

## Funcionalidades

- Genera números pseudoaleatorios normalizados en el intervalo `[0, 1)` con una semilla indicada o una semilla basada en el reloj del sistema.
- Muestra índices, valores generados y valores normalizados en una tabla.
- Exporta los resultados a CSV o los copia al portapapeles.
- Calcula estadísticas descriptivas y ejecuta pruebas de chi-cuadrado, correlación serial, rachas y Kolmogorov-Smirnov.
- Compara MT19937, los generadores congruenciales multiplicativo y lineal, y `random` de Python.
- Presenta histogramas, gráficos de secuencia, correlación y resúmenes visuales de las pruebas.

## Tecnologías

- Python 3
- Tkinter y ttk para la interfaz de escritorio
- NumPy y SciPy para análisis numérico y estadístico
- Matplotlib para gráficos

## Requisitos

- Python 3.7 o posterior.
- Tkinter disponible en la instalación de Python. En algunas distribuciones de Linux se instala como paquete del sistema aparte.
- Las dependencias de `requirements.txt`.

## Instalación y ejecución

Desde la carpeta del proyecto, crea y activa un entorno virtual e instala las dependencias:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

En Linux o macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

En la aplicación, escribe una semilla y la cantidad de valores, o activa la opción de semilla aleatoria; luego elige **Generar**, **Estadísticas**, **Comparar** o **Gráficos**. También puedes usar **Exportar CSV** y **Copiar al Portapapeles** después de generar una secuencia.

## Módulos

| Archivo | Responsabilidad |
| --- | --- |
| `main.py` | Interfaz Tkinter, generación en un hilo de trabajo, presentación y exportación de resultados. |
| `mersenne_twister.py` | Implementación MT19937, generación de valores y función `generar_secuencia(seed, cantidad)`. |
| `estadisticas.py` | Estadísticas descriptivas y pruebas de uniformidad e independencia. |
| `comparador.py` | Generadores congruenciales, `random` de Python y comparación de calidad y rendimiento. |
| `visualizador.py` | Gráficos de distribución, secuencia, correlación y resultados estadísticos. |
| `requirements.txt` | Dependencias de Python. |

## Uso desde Python

El generador también puede usarse sin abrir la interfaz:

```python
from mersenne_twister import generar_secuencia

valores = generar_secuencia(seed=12345, cantidad=10)
print(valores)
```

Para analizar una secuencia:

```python
from estadisticas import AnalizadorEstadistico
from mersenne_twister import generar_secuencia

valores = generar_secuencia(seed=12345, cantidad=1000)
resultado = AnalizadorEstadistico(valores).evaluar_calidad()
print(resultado["nivel"], resultado["puntuacion"])
```

## Configuración y entorno

El proyecto no requiere archivo `.env` ni variables de entorno. La semilla y la cantidad de valores se ingresan en la interfaz o se pasan a las funciones Python.

## Pruebas y ejemplos de módulos

No hay una suite de pruebas automatizada configurada en el repositorio. Los módulos incluyen ejemplos ejecutables para inspección manual:

```powershell
python mersenne_twister.py
python estadisticas.py
python comparador.py
python visualizador.py
```

## Seguridad y uso

MT19937 es un generador pseudoaleatorio de propósito general y **no es criptográficamente seguro**. No lo uses para contraseñas, claves, tokens ni otros datos de seguridad. Las puntuaciones de las pruebas incluidas son herramientas educativas y no constituyen una certificación estadística del generador.

## Licencia

No se especifica una licencia en el repositorio. Consulta al autor antes de redistribuir el proyecto.
