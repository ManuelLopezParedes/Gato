"""Chavez Sandoval Javier
   Lopez Paredes Manuel Eduardo"""
from tkinter import Tk, Button, messagebox
from game_logic import GameLogic
from ai import IA

class GatoGUI:
    def __init__(self, ventana_principal):
        """Inicializa la interfaz gráfica del juego"""
        self.ventana = ventana_principal
        self.ventana.title("Tres en Raya")
        
        self.logica = GameLogic()
        self.ia = IA()
        
        self.botones = [[None for _ in range(3)] for _ in range(3)]
        self.ficha_actual = None
        self.crear_interfaz()
        self.elegir_ficha()

    def crear_interfaz(self):
        """Crea los botones del tablero 3x3"""
        for fila in range(3):
            for columna in range(3):
                boton = Button(
                    self.ventana, 
                    text="", 
                    font=('Arial', 40, 'bold'),
                    width=5, 
                    height=2,
                    command=lambda f=fila, c=columna: self.movimiento_jugador(f, c),
                    bg='lightgray',
                    activebackground='lightgray'
                )
                boton.grid(row=fila, column=columna, padx=5, pady=5)
                self.botones[fila][columna] = boton

    def elegir_ficha(self):
        """Permite al jugador elegir su ficha (X/O)"""
        eleccion = messagebox.askquestion(
            "Elige tu ficha", 
            "¿Quieres ser X? (X va primero)\n\nX será rojo\nO será azul"
        )
        self.ficha_actual = 'X' if eleccion == 'yes' else 'O'
        self.logica.establecer_ficha_jugador(self.ficha_actual)
        self.ia.establecer_ficha(self.logica.obtener_ficha_oponente())
        
        if self.ficha_actual == 'O':
            self.ventana.after(300, self.movimiento_ia)

    def movimiento_jugador(self, fila, columna):
        """Maneja el movimiento del jugador"""
        if self.logica.hacer_movimiento(fila, columna, self.ficha_actual):
            self.actualizar_boton(fila, columna, self.ficha_actual)
            
            if self.logica.verificar_ganador(self.ficha_actual):
                self.resaltar_celdas_ganadoras()
                messagebox.showinfo("Fin del juego", f"¡Jugador {self.ficha_actual} gana!")
                self.reiniciar_juego()
            elif self.logica.es_empate():
                messagebox.showinfo("Fin del juego", "¡Empate!")
                self.reiniciar_juego()
            else:
                self.ventana.after(300, self.movimiento_ia)

    def movimiento_ia(self):
        """Maneja el movimiento de la IA"""
        if not self.logica.juego_terminado():
            movimiento = self.ia.obtener_mejor_movimiento(self.logica)
            if movimiento:
                fila, columna = movimiento
                ficha = self.logica.obtener_ficha_oponente()
                if self.logica.hacer_movimiento(fila, columna, ficha):
                    self.actualizar_boton(fila, columna, ficha)
                    
                    if self.logica.verificar_ganador(ficha):
                        self.resaltar_celdas_ganadoras()
                        messagebox.showinfo("Fin del juego", f"¡IA {ficha} gana!")
                        self.reiniciar_juego()
                    elif self.logica.es_empate():
                        messagebox.showinfo("Fin del juego", "¡Empate!")
                        self.reiniciar_juego()

    def actualizar_boton(self, fila, columna, ficha):
        """Actualiza el botón con la ficha correspondiente"""
        color = 'red' if ficha == 'X' else 'blue'
        self.botones[fila][columna].config(
            text=ficha, 
            fg=color,
            state='disabled',
            disabledforeground=color
        )

    def resaltar_celdas_ganadoras(self):
        """Resalta las celdas ganadoras con color dorado"""
        ficha_ganadora = self.logica.obtener_ganador()
        color = 'gold'
        
        for fila in range(3):
            for columna in range(3):
                if self.logica.tablero[fila][columna] == ficha_ganadora:
                    self.botones[fila][columna].config(bg=color)

    def reiniciar_juego(self):
        """Reinicia el juego"""
        self.logica.reiniciar()
        for fila in range(3):
            for columna in range(3):
                self.botones[fila][columna].config(
                    text="", 
                    state='normal', 
                    bg='lightgray',
                    fg='black'
                )
        self.elegir_ficha()

if __name__ == "__main__":
    root = Tk()
    root.configure(bg='white')
    juego = GatoGUI(root)
    root.mainloop()