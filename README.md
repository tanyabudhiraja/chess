Chess AI Search Algorithms:
---
This is a Python project that plays full games of chess using several search-based AI algorithms, including Minimax, Alpha-Beta Pruning, Iterative Deepening, and a baseline Random AI.

The goal is to compare different search strategies on the same chess engine and evaluate how depth, pruning, and move ordering affect performance.

Project Overview:
---
ChessGame.py – manages the chess board, validates moves, and controls gameplay between two players

MinimaxAI.py – implements the basic Minimax search algorithm

AlphaBetaAI.py – improves Minimax using alpha–beta pruning

IterativeDeepeningAI.py – runs Minimax repeatedly with increasing depth, keeping the best move each iteration

RandomAI.py – selects a random legal move (baseline)

HumanPlayer.py – allows a human to input UCI moves directly

gui_chess.py – PyQt GUI that displays the board and runs AI vs AI games visually

test_chess.py – main script for running AI vs AI matches in the terminal

How to Run:
---
python3 test_chess.py


You can change which AIs play by editing the player assignments inside each script.

Example output:
---
Example from test_chess.py:

Starting game: White = IterativeDeepeningAI, Black = MinimaxAI

move 1: e2e4
move 1... c7c5
move 2: g1f3
...
Game over!
1-0
white won!


The exact sequence will vary depending on search depth and pruning.

Requirements:
---
Python 3.10 or later
python-chess
PyQt5 (for GUI)

Purpose:
---
This project was created as a simple way to understand and compare multiple adversarial search algorithms in a real game environment. It provides a clean, modular framework for experimenting with decision-making, heuristics, search depth, and algorithmic efficiency in Python.
