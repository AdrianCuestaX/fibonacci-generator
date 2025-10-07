"""
Módulo de lógica para calcular la serie de Fibonacci
"""

class FibonacciCalculator:
    """Clase para calcular la serie de Fibonacci"""
    
    def __init__(self):
        self.cache = {}
    
    def calcular_serie(self, n):
        """
        Genera los primeros n números de la serie de Fibonacci
        
        Args:
            n (int): Cantidad de números a generar
            
        Returns:
            list: Lista con los números de Fibonacci
        """
        if n <= 0:
            return []
        elif n == 1:
            return [0]
        elif n == 2:
            return [0, 1]
        
        # Inicializar la serie con los primeros dos números
        serie = [0, 1]
        
        # Generar el resto de la serie
        for i in range(2, n):
            siguiente = serie[i-1] + serie[i-2]
            serie.append(siguiente)
        
        return serie
    
    def calcular_numero(self, n):
        """
        Calcula el n-ésimo número de Fibonacci usando recursión con caché
        
        Args:
            n (int): Posición del número a calcular
            
        Returns:
            int: El n-ésimo número de Fibonacci
        """
        if n in self.cache:
            return self.cache[n]
        
        if n <= 0:
            return 0
        elif n == 1:
            return 1
        else:
            resultado = self.calcular_numero(n-1) + self.calcular_numero(n-2)
            self.cache[n] = resultado
            return resultado
    
    def obtener_estadisticas(self, serie):
        """
        Obtiene estadísticas de la serie de Fibonacci
        
        Args:
            serie (list): Lista de números de Fibonacci
            
        Returns:
            dict: Diccionario con estadísticas
        """
        if not serie:
            return {}
        
        return {
            'total': len(serie),
            'suma': sum(serie),
            'promedio': sum(serie) / len(serie),
            'maximo': max(serie),
            'minimo': min(serie)
        }
