import chess


class ChessCLI:
    def __init__(self):
        self.board = chess.Board()

    def mostrar_tablero(self):
        print(self.board)

    def turno_humano(self):
        while True:
            try:
                move = input(
                    "Ingresa tu movimiento (en notación UCI, por ejemplo e2e4): "
                )
                self.board.push_uci(move)
                break
            except:
                print("Movimiento inválido. Intenta de nuevo.")

    def jugar(self):
        while not self.board.is_game_over():
            self.mostrar_tablero()

            if self.board.turn:
                self.turno_humano()
            else:
                self.turno_humano()
        print("Juego terminado.", self.board.result())