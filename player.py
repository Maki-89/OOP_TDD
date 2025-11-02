from oracle import BaseOracle, ColumnClasification, ColumnRecomendation
import random
from list_utils import all_same

class Player():
    """
    Juega en un tablero después de preguntar a un oráculo
    """

    def __init__(self, name, char = None, opponent = None, oracle = BaseOracle()) -> None:
        self.name = name
        self.char = char
        self._oracle = oracle
        self.opponent = opponent
        self.last_move = None

    @property
    def opponent(self):
        return self._opponent
    
    @opponent.setter
    def opponent(self, other):
        if other != None:
            self._opponent = other
            other._opponent = self

    def play(self, board):
        """
        Elige la mejor columna de aquellas que recomeinda el oráculo
        """
        # pregunto al oráculo
        (best, recommendations) = self._ask_oracle(board)
        # juego en la mejor
        self._play_on(board, best.index)

    def _play_on(self, board, position):
        # juega en la pos
        board.add(self.char, position)
        # guardo mi ultima jugada
        self.last_move = position

    def _ask_oracle(self, board):
        """
        Pregunta al oráculo y devuelve la mejor opción
        """
        # obtenemos las recomendaciones
        recommendations = self._oracle.get_recommendation(board, self)
        # seleccionamos la mejor
        best = self._choose(recommendations)

        return(best, recommendations)

    def _choose(self, recommendation):
        # quitamos las no validas
        valid = list(filter(lambda x : x.classification != ColumnClasification.FULL, recommendation))
        # ordenamos por valor
        valid = sorted(valid, key=lambda x : x.classification.value, reverse=True)
        # si son iguales al azar
        if all_same(valid):
            return random.choice(valid)
        # sino pillo el mejor hueco
        else:
            return valid[0]
        # seleccionamos una al azar
        return random.choice(valid)
    
class HumanPlayer(Player):
    
    def __init__(self, name, char = None):
        super().__init__(name, char)

    def _ask_oracle(self, board):
        """
        Le pido al humano que es mi oráculo
        """
        while True:
            # pedimos columna al humano
            raw = input('Select a column, puny human: ')
            # verificamos que su respuesta no sea una idiotez
            if _is_int(raw) and _is_within_column_range(board, int(raw)) and _is_non_full_column(board, int(raw)):
                # si no lo es, jugamos donde a dicho y salimos del bucle
                pos = int(raw)
                return (ColumnRecomendation(pos, None), None)
            print("Invalido")


    
# funciones de validacion de índice de columna
def _is_non_full_column(board, num):
    return not board._columns[num].is_full()

    
def _is_within_column_range(board, num):
    return num >= 0 and num < len(board)
    
def _is_int(aString):
    try:
        num = int(aString)
        return True
    except:
        return False
        

