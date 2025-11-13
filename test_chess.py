# pip3 install python-chess
import chess
import IterativeDeepeningAI
from RandomAI import RandomAI
from HumanPlayer import HumanPlayer
from MinimaxAI import MinimaxAI
from AlphaBetaAI import AlphaBetaAI
from ChessGame import ChessGame
from IterativeDeepeningAI import IterativeDeepeningAI

import sys


player1 = IterativeDeepeningAI(depth=2, color = "W")
player2 = MinimaxAI(depth=2, color= "B")

game = ChessGame(player1, player2)

while not game.is_game_over():
    print(game)
    game.make_move()


#print(hash(str(game.board)))
print(game)                      
print(game.board.result())
outcome = game.board.outcome()
print(outcome)
if outcome:
    if outcome.winner== chess.WHITE:
        print("white won!")
    elif outcome.winner== chess.BLACK:
        print("black won!")
    else:
        print("draw")
else:
    print("the game is ongoing")