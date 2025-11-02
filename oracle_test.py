from oracle import *
from squareboard import SquareBoard
from player import Player
from settings import BOARD_LENGTH

def test_base_oracle():
    board = SquareBoard.fromList([[None, None, None, None],
                                 ['x', 'o', 'x', 'o'],
                                 ['o', 'o', 'x', 'x'],
                                 ['o', None, None, None]])
    
    expected = [ColumnRecomendation(0, ColumnClasification.MAYBE),
                ColumnRecomendation(1, ColumnClasification.FULL),
                ColumnRecomendation(2, ColumnClasification.FULL),
                ColumnRecomendation(3, ColumnClasification.MAYBE)]
    
    rappel = BaseOracle()

    
    assert rappel.get_recommendation(board, None) == expected

def test_equality():
    cr = ColumnRecomendation(2, ColumnClasification.MAYBE)

    assert cr == cr # son idénticos
    assert cr == ColumnRecomendation(2, ColumnClasification.MAYBE) # equivalentes

    # no equivalentes (cuando no tiene la misma clasificaion)
    
    assert cr != ColumnRecomendation(2, ColumnClasification.FULL)
    assert cr != ColumnRecomendation(3, ColumnClasification.FULL)

def test_is_winning_move():
    winner = Player('Xavier', 'x')
    loser = Player('Otto', 'o')

    empty = SquareBoard()
    almost = SquareBoard.fromList([['o', 'x', 'o', None],
                                   ['o', 'x', 'o', None],
                                   ['x', None, None, None],
                                   [None, None, None, None]])
    oracle = SmartOracle

    # sobre tablero vacío
    for i in range(0, BOARD_LENGTH):
        assert oracle._is_winning_move(empty, i, winner) == False
        assert oracle._is_winning_move(empty, i, loser) == False

    # sobre el tablero de verdad
    for i in range(0, BOARD_LENGTH):
        assert oracle._is_winning_move(almost, i, loser) == False

    assert oracle._is_winning_move(almost, 2, winner)
