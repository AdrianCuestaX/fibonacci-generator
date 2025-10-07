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
        self.root.geometry("650x750")
        self.root.resizable(False, False)

        # Inicializar el calculador
        self.calculador = FibonacciCalculator()

        # Tema actual (inicial: claro)
        self.tema_actual = "claro"
        self.tema_var = tk.BooleanVar(value=False)

        # Configurar estilo inicial
        self.configurar_estilo()

        # Crear la interfaz
        self.crear_interfaz()

        # Centrar la ventana
        self.centrar_ventana()

        # Aplicar tema inicial
        self.aplicar_tema(self.tema_actual)

    def configurar_estilo(self):
        """Configura el estilo de la aplicación"""
        self.style = ttk.Style()

        # Definir temas con colores cuidadosamente seleccionados
        self.temas = {
            "claro": {
                # Colores principales
                "bg": "#FFFFFF",
                "bg_secondary": "#F5F5F5",
                "bg_tertiary": "#E8E8E8",
                "fg": "#2C3E50",
                "fg_secondary": "#34495E",

                # Botones
                "button_bg": "#3498DB",
                "button_hover": "#2980B9",
                "button_fg": "#FFFFFF",
                "button_border": "#2980B9",

                # Entrada de texto
                "entry_bg": "#FFFFFF",
                "entry_fg": "#2C3E50",
                "entry_border": "#BDC3C7",
                "entry_focus": "#3498DB",

                # Área de texto
                "text_bg": "#FFFFFF",
                "text_fg": "#2C3E50",
                "text_select_bg": "#3498DB",
                "text_select_fg": "#FFFFFF",

                # Labels y títulos
                "label_fg": "#2C3E50",
                "title_fg": "#2C3E50",
                "subtitle_fg": "#7F8C8D",

                # Mensajes de error
                "error_fg": "#E74C3C",
                "error_bg": "#FADBD8",

                # Frames y bordes
                "frame_bg": "#F5F5F5",
                "border_color": "#E0E0E0",
                "separator_color": "#E0E0E0",

                # Switch del tema
                "switch_bg": "#BDC3C7",
                "switch_on": "#3498DB",
                "switch_off": "#ECF0F1"
            },
            "oscuro": {
                # Colores principales
                "bg": "#1A1A1A",
                "bg_secondary": "#2D2D2D",
                "bg_tertiary": "#3A3A3A",
                "fg": "#E0E0E0",
                "fg_secondary": "#B0B0B0",

                # Botones
                "button_bg": "#4A90E2",
                "button_hover": "#357ABD",
                "button_fg": "#FFFFFF",
                "button_border": "#357ABD",

                # Entrada de texto
                "entry_bg": "#2D2D2D",
                "entry_fg": "#E0E0E0",
                "entry_border": "#4A4A4A",
                "entry_focus": "#4A90E2",

                # Área de texto
                "text_bg": "#2D2D2D",
                "text_fg": "#E0E0E0",
                "text_select_bg": "#4A90E2",
                "text_select_fg": "#FFFFFF",

                # Labels y títulos
                "label_fg": "#E0E0E0",
                "title_fg": "#FFFFFF",
                "subtitle_fg": "#B0B0B0",

                # Mensajes de error
                "error_fg": "#FF6B6B",
                "error_bg": "#3A2020",

                # Frames y bordes
                "frame_bg": "#2D2D2D",
                "border_color": "#4A4A4A",
                "separator_color": "#4A4A4A",

                # Switch del tema
                "switch_bg": "#4A4A4A",
                "switch_on": "#4A90E2",
                "switch_off": "#2D2D2D"
            }
        }

    def aplicar_tema(self, tema):
        """Aplica el tema seleccionado a toda la interfaz"""
        colores = self.temas[tema]

        # Configurar fondo de la ventana principal
        self.root.configure(bg=colores["bg"])

        # Configurar estilos ttk
        self.style.theme_use('clam')

        # Configurar botones
        self.style.configure('TButton',
            background=colores["button_bg"],
            foreground=colores["button_fg"],
            bordercolor=colores["button_border"],
            focuscolor='none',
            padding=(10, 8),
            relief="flat",
            borderwidth=1
        )
        self.style.map('TButton',
            background=[('active', colores["button_hover"]), ('pressed', colores["button_hover"])],
            bordercolor=[('active', colores["button_border"])],
            foreground=[('active', colores["button_fg"])]
        )

        # Configurar labels
        self.style.configure('TLabel',
            background=colores["bg"],
            foreground=colores["label_fg"]
        )

        self.style.configure('Title.TLabel',
            background=colores["bg"],
            foreground=colores["title_fg"],
            font=('Arial', 16, 'bold')
        )

        self.style.configure('Subtitle.TLabel',
            background=colores["bg"],
            foreground=colores["subtitle_fg"],
            font=('Arial', 11)
        )

        # Configurar frames
        self.style.configure('TFrame',
            background=colores["bg"],
            borderwidth=0
        )

        self.style.configure('Card.TFrame',
            background=colores["bg_secondary"],
            relief="flat",
            borderwidth=1
        )

        # Configurar LabelFrame
        self.style.configure('TLabelframe',
            background=colores["bg_secondary"],
            foreground=colores["label_fg"],
            bordercolor=colores["border_color"],
            relief="flat"
        )
        self.style.configure('TLabelframe.Label',
            background=colores["bg_secondary"],
            foreground=colores["label_fg"]
        )

        # Configurar Entry
        self.style.configure('TEntry',
            fieldbackground=colores["entry_bg"],
            foreground=colores["entry_fg"],
            bordercolor=colores["entry_border"],
            insertcolor=colores["entry_fg"],
            selectbackground=colores["text_select_bg"],
            selectforeground=colores["text_select_fg"]
        )
        self.style.map('TEntry',
            bordercolor=[('focus', colores["entry_focus"])]
        )

        # Configurar Checkbutton para el switch
        self.style.configure('Switch.TCheckbutton',
            background=colores["bg"],
            foreground=colores["label_fg"],
            focuscolor='none'
        )

        # Actualizar widgets existentes si ya están creados
        if hasattr(self, 'main_frame'):
            self.actualizar_widgets_recursivo(self.root, colores)

    def actualizar_widgets_recursivo(self, widget, colores):
        """Actualiza recursivamente todos los widgets con los colores del tema"""
        try:
            # Actualizar widgets tk nativos
            if isinstance(widget, tk.Text):
                widget.configure(
                    bg=colores["text_bg"],
                    fg=colores["text_fg"],
                    insertbackground=colores["text_fg"],
                    selectbackground=colores["text_select_bg"],
                    selectforeground=colores["text_select_fg"]
                )
            elif isinstance(widget, tk.Frame):
                widget.configure(bg=colores["bg"])
            elif isinstance(widget, tk.Label):
                # Preservar el color de error si es el label de error
                if hasattr(widget, '_is_error_label'):
                    widget.configure(bg=colores["bg"])
                else:
                    widget.configure(bg=colores["bg"], fg=colores["label_fg"])

            # Actualizar el canvas del switch personalizado
            if hasattr(widget, '_is_theme_switch'):
                self.actualizar_switch()

            # Recursión para widgets hijos
            for child in widget.winfo_children():
                self.actualizar_widgets_recursivo(child, colores)

        except Exception:
            pass

    def crear_switch_personalizado(self, parent):
        """Crea un switch personalizado para el tema"""
        switch_frame = tk.Frame(parent, bg=self.temas[self.tema_actual]["bg"])
        switch_frame._is_theme_switch = True

        # Label
        label = tk.Label(
            switch_frame,
            text="Modo Oscuro",
            bg=self.temas[self.tema_actual]["bg"],
            fg=self.temas[self.tema_actual]["label_fg"],
            font=('Arial', 10)
        )
        label.pack(side=tk.LEFT, padx=(0, 10))

        # Canvas para el switch
        self.switch_canvas = tk.Canvas(
            switch_frame,
            width=50,
            height=25,
            highlightthickness=0,
            bg=self.temas[self.tema_actual]["bg"]
        )
        self.switch_canvas.pack(side=tk.LEFT)

        # Dibujar el switch
        self.switch_bg = self.switch_canvas.create_rounded_rectangle(
            2, 2, 48, 23, 10,
            fill=self.temas[self.tema_actual]["switch_off"],
            outline=""
        )

        self.switch_circle = self.switch_canvas.create_oval(
            4, 4, 21, 21,
            fill="#FFFFFF",
            outline=""
        )

        # Bind eventos
        self.switch_canvas.bind("<Button-1>", lambda e: self.toggle_tema())

        return switch_frame

    def toggle_tema(self):
        """Cambia entre temas y anima el switch"""
        # Cambiar tema
        self.tema_actual = "oscuro" if self.tema_actual == "claro" else "claro"
        self.tema_var.set(self.tema_actual == "oscuro")

        # Animar switch
        self.animar_switch()

        # Aplicar tema
        self.aplicar_tema(self.tema_actual)

    def animar_switch(self):
        """Anima el switch del tema"""
        colores = self.temas[self.tema_actual]

        if self.tema_actual == "oscuro":
            # Mover a la derecha
            self.switch_canvas.coords(self.switch_circle, 29, 4, 46, 21)
            self.switch_canvas.itemconfig(self.switch_bg, fill=colores["switch_on"])
        else:
            # Mover a la izquierda
            self.switch_canvas.coords(self.switch_circle, 4, 4, 21, 21)
            self.switch_canvas.itemconfig(self.switch_bg, fill=colores["switch_off"])

    def actualizar_switch(self):
        """Actualiza los colores del switch según el tema"""
        colores = self.temas[self.tema_actual]
        self.switch_canvas.configure(bg=colores["bg"])

        if self.tema_actual == "oscuro":
            self.switch_canvas.itemconfig(self.switch_bg, fill=colores["switch_on"])
        else:
            self.switch_canvas.itemconfig(self.switch_bg, fill=colores["switch_off"])

    def crear_interfaz(self):
        """Crea todos los componentes de la interfaz"""
        # Frame principal con padding
        self.main_frame = ttk.Frame(self.root, style='TFrame')
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Header con switch de tema
        header_frame = ttk.Frame(self.main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 20))

        # Switch de tema en la esquina superior derecha
        switch_frame = self.crear_switch_personalizado(header_frame)
        switch_frame.pack(side=tk.RIGHT)

        # Frame de entrada (card style)
        input_card = ttk.Frame(self.main_frame, style='Card.TFrame', padding=20)
        input_card.pack(fill=tk.X, pady=(0, 15))

        self.input_frame = InputFrame(input_card, self.calcular)
        self.input_frame.pack(fill=tk.X)

        # Frame de resultados (card style)
        result_card = ttk.Frame(self.main_frame, style='Card.TFrame', padding=20)
        result_card.pack(fill=tk.BOTH, expand=True, pady=(0, 15))

        self.resultado_frame = ResultadoFrame(result_card)
        self.resultado_frame.pack(fill=tk.BOTH, expand=True)

        # Frame de botones
        self.boton_frame = BotonFrame(self.main_frame, self.limpiar, self.salir)
        self.boton_frame.pack(pady=(0, 10))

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


# Extensión para Canvas con rectángulos redondeados
def _create_rounded_rectangle(self, x1, y1, x2, y2, radius, **kwargs):
    """Crea un rectángulo con esquinas redondeadas"""
    points = []
    for x, y in [(x1, y1 + radius), (x1, y1), (x1 + radius, y1),
                 (x2 - radius, y1), (x2, y1), (x2, y1 + radius),
                 (x2, y2 - radius), (x2, y2), (x2 - radius, y2),
                 (x1 + radius, y2), (x1, y2), (x1, y2 - radius)]:
        points.extend([x, y])

    return self.create_polygon(points, smooth=True, **kwargs)

tk.Canvas.create_rounded_rectangle = _create_rounded_rectangle


def main():
    """Función principal para ejecutar la aplicación"""
    root = tk.Tk()
    app = FibonacciApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
