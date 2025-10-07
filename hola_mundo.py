def fibonacci(n):
    """Genera los primeros n números de la serie de Fibonacci"""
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

# Solicitar al usuario cuántos números quiere ver
try:
    cantidad = int(input("¿Cuántos números de la serie de Fibonacci deseas ver? "))
    
    if cantidad <= 0:
        print("Por favor, ingresa un número positivo.")
    else:
        resultado = fibonacci(cantidad)
        print(f"\nLos primeros {cantidad} números de la serie de Fibonacci son:")
        print(resultado)
        
        # Mostrar la serie de forma más visual
        print("\nSerie completa:")
        print(" -> ".join(map(str, resultado)))
        
except ValueError:
    print("Error: Por favor ingresa un número válido.")
