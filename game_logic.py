"""Chavez Sandoval Javier
   Lopez Paredes Manuel Eduardo"""
class GameLogic:
    def __init__(self):
        """Inicializa el estado del juego con un tablero vacío 3x3"""
        self.tablero = [[' ' for _ in range(3)] for _ in range(3)]
        self.ficha_jugador = None
        self.ganador = None
        self.jugador_actual = 'X'

    def reiniciar(self):
        """Reinicia el juego al estado inicial"""
        self.__init__()

    def establecer_ficha_jugador(self, ficha):
        """Establece la ficha que usará el jugador"""
        self.ficha_jugador = ficha

    def obtener_ficha_oponente(self):
        """Devuelve la ficha del oponente (IA)"""
        return 'O' if self.ficha_jugador == 'X' else 'X'

    def hacer_movimiento(self, fila, columna, ficha):
        """Realiza un movimiento en el tablero"""
        if self.tablero[fila][columna] == ' ' and self.ganador is None:
            self.tablero[fila][columna] = ficha
            if self.verificar_ganador(ficha):
                self.ganador = ficha
            self.jugador_actual = 'O' if ficha == 'X' else 'X'
            return True
        return False

    def verificar_ganador(self, ficha):
        """
        Verifica si la ficha especificada ha ganado
        Args:
            ficha: 'X' o 'O' a verificar
        Returns:
            True si hay un ganador, False si no
        """
        # Verificar filas y columnas
        for i in range(3):
            if all(self.tablero[i][j] == ficha for j in range(3)):  # Filas
                return True
            if all(self.tablero[j][i] == ficha for j in range(3)):  # Columnas
                return True
        
        # Verificar diagonales
        if all(self.tablero[i][i] == ficha for i in range(3)):      # Diagonal principal
            return True
        if all(self.tablero[i][2-i] == ficha for i in range(3)):    # Diagonal secundaria
            return True
        
        return False

    def es_empate(self):
        """Verifica si el juego terminó en empate"""
        return all(self.tablero[i][j] != ' ' for i in range(3) for j in range(3)) and self.ganador is None

    def juego_terminado(self):
        """Verifica si el juego ha terminado (ganador o empate)"""
        return self.ganador is not None or self.es_empate()

    def obtener_movimientos_disponibles(self):
        """Devuelve movimientos disponibles como tuplas (fila, columna)"""
        return [(i, j) for i in range(3) for j in range(3) if self.tablero[i][j] == ' ']

    def obtener_jugador_actual(self):
        """Devuelve la ficha del jugador actual"""
        return self.jugador_actual

    def obtener_ganador(self):
        """Devuelve la ficha del ganador (None si no hay)"""
        return self.ganador