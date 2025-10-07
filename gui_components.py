"""
Componentes de interfaz gráfica reutilizables
"""

import tkinter as tk
from tkinter import ttk, scrolledtext

class InputFrame(ttk.Frame):
    """Frame para entrada de datos"""

    def __init__(self, parent, on_calculate):
        super().__init__(parent, padding="10")
        self.on_calculate = on_calculate
        self.crear_widgets()

    def crear_widgets(self):
        """Crea los widgets del frame de entrada"""
        # Título
        self.titulo = ttk.Label(
            self,
            text="Generador de Serie de Fibonacci",
            style='Title.TLabel'
        )
        self.titulo.grid(row=0, column=0, columnspan=2, pady=(0, 20))

        # Label y entrada
        self.label = ttk.Label(
            self,
            text="¿Cuántos números deseas generar?",
            style='Subtitle.TLabel'
        )
        self.label.grid(row=1, column=0, columnspan=2, pady=(0, 10))

        # Frame para entrada y botón
        input_frame = ttk.Frame(self)
        input_frame.grid(row=2, column=0, columnspan=2, pady=(0, 10))

        self.entry = ttk.Entry(
            input_frame,
            width=15,
            font=('Arial', 12),
            style='TEntry'
        )
        self.entry.pack(side=tk.LEFT, padx=(0, 10))
        self.entry.bind('<Return>', lambda e: self.on_calculate())
        self.entry.focus()

        self.boton_calcular = ttk.Button(
            input_frame,
            text="Calcular",
            command=self.on_calculate,
            style='TButton'
        )
        self.boton_calcular.pack(side=tk.LEFT)

        # Label para mensajes de error
        self.label_error = tk.Label(
            self,
            text="",
            font=('Arial', 10),
            fg="#E74C3C"
        )
        self.label_error._is_error_label = True
        self.label_error.grid(row=3, column=0, columnspan=2, pady=(5, 0))

    def obtener_valor(self):
        """Obtiene el valor ingresado"""
        return self.entry.get()

    def mostrar_error(self, mensaje):
        """Muestra un mensaje de error"""
        self.label_error.config(text=mensaje)

    def limpiar_error(self):
        """Limpia el mensaje de error"""
        self.label_error.config(text="")


class ResultadoFrame(ttk.Frame):
    """Frame para mostrar resultados"""

    def __init__(self, parent):
        super().__init__(parent, padding="10")
        self.crear_widgets()

    def crear_widgets(self):
        """Crea los widgets del frame de resultados"""
        # Título de resultados
        self.titulo = ttk.Label(
            self,
            text="Resultados:",
            style='Title.TLabel'
        )
        self.titulo.pack(pady=(0, 10))

        # Área de texto con scroll para mostrar la serie
        text_frame = ttk.Frame(self)
        text_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        self.texto_resultado = scrolledtext.ScrolledText(
            text_frame,
            width=50,
            height=10,
            font=('Consolas', 10),
            wrap=tk.WORD,
            relief=tk.FLAT,
            borderwidth=1
        )
        self.texto_resultado.pack(fill=tk.BOTH, expand=True)

        # Frame para estadísticas
        self.stats_frame = ttk.LabelFrame(
            self,
            text="Estadísticas",
            padding="15",
            style='TLabelframe'
        )
        self.stats_frame.pack(fill=tk.BOTH, expand=True)

        self.label_stats = ttk.Label(
            self.stats_frame,
            text="",
            font=('Arial', 10),
            justify=tk.LEFT,
            style='TLabel'
        )
        self.label_stats.pack()

    def mostrar_resultado(self, serie, estadisticas):
        """
        Muestra los resultados de la serie de Fibonacci

        Args:
            serie (list): Lista de números de Fibonacci
            estadisticas (dict): Diccionario con estadísticas
        """
        # Limpiar texto anterior
        self.texto_resultado.delete(1.0, tk.END)

        # Mostrar la serie en formato de lista
        self.texto_resultado.insert(tk.END, "Serie completa:\n", "titulo")
        self.texto_resultado.insert(tk.END, f"{serie}\n\n")

        # Mostrar la serie en formato visual
        self.texto_resultado.insert(tk.END, "Visualización:\n", "titulo")
        serie_visual = " → ".join(map(str, serie[:20]))  # Limitar a 20 para visualización
        if len(serie) > 20:
            serie_visual += " → ..."
        self.texto_resultado.insert(tk.END, serie_visual)

        # Configurar tags para mejor visualización
        self.texto_resultado.tag_config("titulo", font=('Consolas', 10, 'bold'))

        # Mostrar estadísticas
        if estadisticas:
            stats_text = f"""Total de números: {estadisticas['total']}
Suma total: {estadisticas['suma']:,}
Promedio: {estadisticas['promedio']:.2f}
Número máximo: {estadisticas['maximo']:,}
Número mínimo: {estadisticas['minimo']}"""
            self.label_stats.config(text=stats_text)

    def limpiar(self):
        """Limpia los resultados"""
        self.texto_resultado.delete(1.0, tk.END)
        self.label_stats.config(text="")


class BotonFrame(ttk.Frame):
    """Frame para botones de acción"""

    def __init__(self, parent, on_limpiar, on_salir):
        super().__init__(parent, padding="10")
        self.on_limpiar = on_limpiar
        self.on_salir = on_salir
        self.crear_widgets()

    def crear_widgets(self):
        """Crea los botones de acción"""
        # Frame contenedor para centrar botones
        button_container = ttk.Frame(self)
        button_container.pack()

        self.boton_limpiar = ttk.Button(
            button_container,
            text="Limpiar",
            command=self.on_limpiar,
            style='TButton'
        )
        self.boton_limpiar.pack(side=tk.LEFT, padx=5)

        self.boton_salir = ttk.Button(
            button_container,
            text="Salir",
            command=self.on_salir,
            style='TButton'
        )
        self.boton_salir.pack(side=tk.LEFT, padx=5)
