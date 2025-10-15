"""Chavez Sandoval Javier
   Lopez Paredes Manuel Eduardo"""
class IA:
    def __init__(self):
        """Inicializa la IA sin ficha (se establecerá luego)"""
        self.ficha = None
        self.ficha_oponente = None

    def establecer_ficha(self, ficha):
        """Establece la ficha que usará la IA y determina la del oponente"""
        self.ficha = ficha
        self.ficha_oponente = 'O' if ficha == 'X' else 'X'

    def obtener_mejor_movimiento(self, logica_juego):
        """
        Determina el mejor movimiento para la IA usando estrategia inteligente
        Args:
            logica_juego: Instancia de LogicaJuego con el estado actual del juego
        Returns:
            Tupla (fila, columna) con el mejor movimiento o None si no hay movimientos
        """
        tablero = logica_juego.tablero
        
        # 1. Verificar si podemos ganar en el próximo movimiento
        movimiento_ganador = self.encontrar_movimiento_ganador(tablero, self.ficha)
        if movimiento_ganador:
            return movimiento_ganador

        # 2. Bloquear al oponente si puede ganar
        movimiento_bloqueo = self.encontrar_movimiento_ganador(tablero, self.ficha_oponente)
        if movimiento_bloqueo:
            return movimiento_bloqueo

        # 3. Tomar el centro si está disponible
        if tablero[1][1] == ' ':
            return (1, 1)

        # 4. Tomar una esquina si está disponible
        esquinas = [(0, 0), (0, 2), (2, 0), (2, 2)]
        esquinas_disponibles = [mov for mov in esquinas if tablero[mov[0]][mov[1]] == ' ']
        if esquinas_disponibles:
            return esquinas_disponibles[0]

        # 5. Tomar cualquier movimiento disponible
        movimientos_disponibles = logica_juego.obtener_movimientos_disponibles()
        if movimientos_disponibles:
            return movimientos_disponibles[0]

        return None

    def encontrar_movimiento_ganador(self, tablero, ficha):
        """
        Busca un movimiento ganador para la ficha especificada
        Args:
            tablero: Tablero actual 3x3
            ficha: 'X' o 'O' a verificar
        Returns:
            Tupla (fila, columna) del movimiento ganador, o None si no existe
        """
        for fila in range(3):
            for columna in range(3):
                if tablero[fila][columna] == ' ':
                    # Simular movimiento
                    tablero[fila][columna] = ficha
                    # Verificar si gana
                    es_ganador = self.verificar_ganador(tablero, ficha)
                    # Deshacer movimiento
                    tablero[fila][columna] = ' '
                    if es_ganador:
                        return (fila, columna)
        return None

    def verificar_ganador(self, tablero, ficha):
        """
        Verifica si la ficha especificada ha ganado
        Args:
            tablero: Tablero 3x3
            ficha: 'X' o 'O' a verificar
        Returns:
            True si hay un ganador, False si no
        """
        # Verificar filas y columnas
        for i in range(3):
            if all(tablero[i][j] == ficha for j in range(3)):  # Filas
                return True
            if all(tablero[j][i] == ficha for j in range(3)):  # Columnas
                return True
        
        # Verificar diagonales
        if all(tablero[i][i] == ficha for i in range(3)):      # Diagonal principal
            return True
        if all(tablero[i][2-i] == ficha for i in range(3)):    # Diagonal secundaria
            return True
        
        return False