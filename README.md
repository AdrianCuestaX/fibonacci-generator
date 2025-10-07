# Generador de Serie de Fibonacci con Interfaz Gráfica

Este proyecto implementa un generador de la serie de Fibonacci con una interfaz gráfica de usuario (GUI) usando Tkinter.

## Estructura del Proyecto

```
├── fibonacci_logic.py      # Lógica de cálculo de Fibonacci
├── gui_components.py        # Componentes reutilizables de la GUI
├── fibonacci_gui.py         # Aplicación principal
├── hola_mundo.py           # Script original (versión consola)
└── README.md               # Este archivo
```

## Archivos y Componentes

### 1. fibonacci_logic.py
Contiene la lógica de negocio:
- **FibonacciCalculator**: Clase principal para cálculos
  - `calcular_serie(n)`: Genera los primeros n números de Fibonacci
  - `calcular_numero(n)`: Calcula el n-ésimo número usando recursión con caché
  - `obtener_estadisticas(serie)`: Calcula estadísticas de la serie

### 2. gui_components.py
Componentes reutilizables de la interfaz:
- **InputFrame**: Frame para entrada de datos con validación
- **ResultadoFrame**: Frame para mostrar resultados y estadísticas
- **BotonFrame**: Frame con botones de acción (Limpiar, Salir)

### 3. fibonacci_gui.py
Aplicación principal que integra todos los componentes:
- **FibonacciApp**: Clase principal de la aplicación
  - Gestiona la interfaz completa
  - Coordina la interacción entre componentes
  - Maneja eventos y validaciones

## Características

- ✅ Interfaz gráfica intuitiva y moderna
- ✅ Validación de entrada de datos
- ✅ Visualización de la serie en múltiples formatos
- ✅ Estadísticas automáticas (suma, promedio, máximo, mínimo)
- ✅ Área de texto con scroll para series largas
- ✅ Límite de 1000 números para evitar problemas de rendimiento
- ✅ Mensajes de error claros y útiles
- ✅ Arquitectura modular y orientada a objetos

## Requisitos

- Python 3.x
- Tkinter (incluido por defecto en Python)

## Uso

### Ejecutar la aplicación con interfaz gráfica:

```bash
python fibonacci_gui.py
```

### Ejecutar la versión de consola:

```bash
python hola_mundo.py
```

## Ejemplo de Uso

1. Ejecuta `fibonacci_gui.py`
2. Ingresa un número (por ejemplo: 10)
3. Haz clic en "Calcular" o presiona Enter
4. Observa los resultados:
   - Serie completa en formato de lista
   - Visualización con flechas
   - Estadísticas detalladas

## Serie de Fibonacci

La serie de Fibonacci es una secuencia donde cada número es la suma de los dos anteriores:

```
0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144...
```

Fórmula: F(n) = F(n-1) + F(n-2), donde F(0) = 0 y F(1) = 1

## Autor

Creado como proyecto educativo para demostrar:
- Programación orientada a objetos en Python
- Desarrollo de interfaces gráficas con Tkinter
- Separación de responsabilidades (lógica vs presentación)
- Buenas prácticas de programación
