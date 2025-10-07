"""
Aplicación principal de la interfaz gráfica de Fibonacci
"""

import tkinter as tk
from tkinter import ttk
from fibonacci_logic import FibonacciCalculator
from gui_components import InputFrame, ResultadoFrame, BotonFrame


class FibonacciApp:
    """Clase principal de la aplicación"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Generador de Fibonacci")
        self.root.geometry("600x700")
        self.root.resizable(False, False)
        
        # Inicializar el calculador
        self.calculador = FibonacciCalculator()
        
        # Configurar estilo
        self.configurar_estilo()
        
        # Crear la interfaz
        self.crear_interfaz()
        
        # Centrar la ventana
        self.centrar_ventana()
    
    def configurar_estilo(self):
        """Configura el estilo de la aplicación"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configurar colores
        self.root.configure(bg='#f0f0f0')
        
        # Configurar estilos de botones
        style.configure('TButton', padding=6, relief="flat", background="#4CAF50")
        style.map('TButton', background=[('active', '#45a049')])
    
    def crear_interfaz(self):
        """Crea todos los componentes de la interfaz"""
        # Frame principal
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Frame de entrada
        self.input_frame = InputFrame(main_frame, self.calcular)
        self.input_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Separador
        separador = ttk.Separator(main_frame, orient='horizontal')
        separador.pack(fill=tk.X, pady=10)
        
        # Frame de resultados
        self.resultado_frame = ResultadoFrame(main_frame)
        self.resultado_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Separador
        separador2 = ttk.Separator(main_frame, orient='horizontal')
        separador2.pack(fill=tk.X, pady=10)
        
        # Frame de botones
        self.boton_frame = BotonFrame(main_frame, self.limpiar, self.salir)
        self.boton_frame.pack()
    
    def calcular(self):
        """Calcula y muestra la serie de Fibonacci"""
        # Limpiar error anterior
        self.input_frame.limpiar_error()
        
        try:
            # Obtener el valor ingresado
            valor = self.input_frame.obtener_valor()
            
            if not valor:
                self.input_frame.mostrar_error("Por favor, ingresa un número")
                return
            
            # Convertir a entero
            cantidad = int(valor)
            
            # Validar que sea positivo
            if cantidad <= 0:
                self.input_frame.mostrar_error("Por favor, ingresa un número positivo")
                return
            
            # Validar que no sea demasiado grande
            if cantidad > 1000:
                self.input_frame.mostrar_error("Por favor, ingresa un número menor a 1000")
                return
            
            # Calcular la serie
            serie = self.calculador.calcular_serie(cantidad)
            
            # Obtener estadísticas
            estadisticas = self.calculador.obtener_estadisticas(serie)
            
            # Mostrar resultados
            self.resultado_frame.mostrar_resultado(serie, estadisticas)
            
        except ValueError:
            self.input_frame.mostrar_error("Por favor, ingresa un número válido")
        except Exception as e:
            self.input_frame.mostrar_error(f"Error: {str(e)}")
    
    def limpiar(self):
        """Limpia todos los campos y resultados"""
        self.input_frame.entry.delete(0, tk.END)
        self.input_frame.limpiar_error()
        self.resultado_frame.limpiar()
    
    def salir(self):
        """Cierra la aplicación"""
        self.root.quit()
    
    def centrar_ventana(self):
        """Centra la ventana en la pantalla"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')


def main():
    """Función principal para ejecutar la aplicación"""
    root = tk.Tk()
    app = FibonacciApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
