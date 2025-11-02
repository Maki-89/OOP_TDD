import pyfiglet
from enum import Enum, auto
from match import Match
from player import Player, HumanPlayer
from squareboard import SquareBoard
from list_utils import reverse_matrix
from beautifultable import BeautifulTable
from settings import BOARD_LENGTH
from oracle import SmartOracle, BaseOracle


class RoundType(Enum):
    COMPUTER_VS_COMPUTER = auto()
    COMPUTER_VS_HUMAN = auto()

class DifficultyLevel(Enum):
        LOW = auto()
        MEDIUM = auto()
        HIGH = auto()

class Game:

    def __init__(self, round_type = RoundType.COMPUTER_VS_COMPUTER, match = Match(Player('Chip'), Player('Chop'))):
        # guardar valores recibidos
        self.round_type = round_type
        self.match = match

        # tablero vacío sobre el que jugar
        self.board = SquareBoard()

    def start(self):
        # imprimo el nombre del juego
        self.print_logo()
        # configuro la partida
        self._configure_by_user()
        # arranco el game loop
        self._start_game_loop()

    
    def print_logo(self):
        logo = pyfiglet.Figlet(font='stop')
        print(logo.renderText('Connecta'))

    def _start_game_loop(self):
        # bucle inficito
        while True:
            # obtengo jugador del turno
            current_player = self.match.next_player
            # le hago jugar
            current_player.play(self.board)
            # muestro su jugada
            self.display_move(current_player)
            # imprimo el tablero
            self.display_board()
            # si el juego ha terminado...
            if self._is_game_over():
                # muestro resiltado final
                self.display_result()
                # salgo del bucle
                break

    def display_move(self, player):
        print(f'\n {player.name}({player.char}) has moved in columna {player.last_move}')

    def display_board(self):
        """
        Imprimir el tablero en su estado actual
        """
        # obtenemos matriz de caracteres a partir del tablero
        matrix = self.board.as_matrix()
        matrix = reverse_matrix(matrix)
        # crear la tabla de beautifultable
        bt = BeautifulTable()
        for col in matrix:
            bt.columns.append(col)
        bt.columns.header = [str(i) for i in range(BOARD_LENGTH)]
        # imprimirla
        print(bt)

    def display_result(self):
        winner = self.match.get_winner(self.board)
        if winner is not None:
            print(f'\n{winner.name} ({winner.char}) wins!!!')
        else:
            player_x = self.match.get_player("x")
            player_o = self.match.get_player("o")
            print(f'\nA tie between {player_x.name} (x) and {player_o.name} (o)')


    def _is_game_over(self):
        """
        El juego se acaba cuando uno gana o empate
        """
        winner = self.match.get_winner(self.board)
        if winner != None:
            # hay vencedor
            return True
        elif self.board.is_full():
            # empate
            return True
        else:
            return False


    def _configure_by_user(self):
        """
        Pido al usuario valores deseados para match y tipo de partida
        """

        # determino el tipo de partida (humano vs comp, comp vs comp)
        self.round_type = self._get_round_type()

        # preguntamos nivel de dificultad
        if self.round_type == RoundType.COMPUTER_VS_HUMAN:
            self._difficulty_level = self._get_difficulty_level()

        # Creamos los dos jugadores
        self.match = self._make_match()
    
    def _get_difficulty_level(self):
        """
        Pregunta al usuario cómo de listo quiere que sea su oponente
        """
        print("""
        Chose your opponent, human:

        1) Bender: for clowns and wimps
        2) T-800: you may regret it
        3) T-1000: Don't even think about it!
        """)
        while True:
            response = input('Please type 1, 2 or 3: ').strip()
            if response == '1':
                level = DifficultyLevel.LOW
                break
            elif response == '2':
                level = DifficultyLevel.MEDIUM
                break
            elif response == '3':
                level = DifficultyLevel.HIGH
                break
        return level

    def _get_round_type(self):
        """
        Pregunta al usuario el tipo de ronda a jugar.
        """
    
        print("""Select type of round:
        1) Computer vs Computer
        2) Computer vs Human""")
    
        response = ""
        while response != "1" and response != "2":
            response = input("Please type either 1 or 2: ")
    
        if response == "1":
            return RoundType.COMPUTER_VS_COMPUTER
        else:
            return RoundType.COMPUTER_VS_HUMAN
    
    def _make_match(self):
        """
        Player1 siempre será el ordeñador
        """
        _levels = {DifficultyLevel.LOW: BaseOracle(),
                   DifficultyLevel.MEDIUM: SmartOracle(),
                   DifficultyLevel.HIGH: LearningOracle()}

        _names = {DifficultyLevel.LOW: 'Bender',
                  DifficultyLevel.MEDIUM: 'T-800',
                  DifficultyLevel.HIGH: 'T-1000'}

        if self.round_type == RoundType.COMPUTER_VS_COMPUTER:
            # ambos jugadores robóticos
            player1 = ReportingPlayer('T-X', oracle=LearningOracle())
            player2 = ReportingPlayer('T-1000', oracle=LearningOracle())
        else:
            # humano contro ordenador
            player1 = ReportingPlayer(
                name=_names[self._difficulty_level], oracle=_levels[self._difficulty_level])
            player2 = HumanPlayer(name=input('Enter your name, puny human: '))

        # creamos la partida
        return Match(player1, player2)
