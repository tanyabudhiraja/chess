import chess
from math import inf
import numpy as np
import random

class AlphaBetaAI():
    def __init__(self, depth,color):
        self.depth = depth
        self.color=color

    def choose_move(self, board):
        best_move = None
        best_score = -np.inf

        for move in board.legal_moves:
            board.push(move)
            score = self.alphabeta(board, self.depth - 1, -np.inf, np.inf, False)
            board.pop()

            if score > best_score:
                best_score = score
                best_move = move

        return best_move

    def minimax(self,board):
        best_move = None
        best_score = -np.inf
        moves = list(board.legal_moves)
        random.shuffle(moves)
        for move in moves:
            board.push(move)
            score = self.min_value(board,self.depth)
            board.pop()
            if score > best_score:
                best_score = score
                best_move = move
        return best_move, best_score


    def max_value(self, board,depth):
        if depth==0:
            return self.evaluation(board)

        v = -np.inf
        moves = list(board.legal_moves)
        for move in moves:
            board.push(move)
            v = max(v, self.min_value(board,depth-1))
            board.pop()
        return v

    def min_value(self, board,depth):
        if depth==0:
            return self.evaluation(board)

        v = np.inf
        moves = list(board.legal_moves)
        for move in moves:
            board.push(move)
            #print score
            v=min(v,self.max_value(board,depth-1))
            board.pop()
        return v
    
    def evaluation(self, board): 
        outcome = board.outcome()
        if outcome is not None:  # Check if the game has ended
            winner = outcome.winner
            if winner is not None:  # Check if there's a winner
                if self.color=="W" and winner: #you are white and white won
                    return 10000
                if self.color=="W" and not winner: #you are white and black won
                    return 0
                if self.color=="B" and winner: #you are black and white won
                    return 0
                if self.color=="B" and not winner: #you are black and black won
                    return 10000
        ####
        values = {chess.PAWN: 1, chess.KNIGHT: 3, chess.BISHOP: 3, chess.ROOK: 5, chess.QUEEN: 9}
        w_score = 0
        b_score = 0
        for piece, value in values.items():
            w_score += value * len(board.pieces(piece, chess.WHITE))
            b_score += value * len(board.pieces(piece, chess.BLACK))
        if self.color=="W":
            score=w_score-b_score
        if self.color=="B":
            score=b_score-w_score
        return score
    
    def alphabeta(self, board, depth, alpha, beta, is_max):
        # stop when depth is 0
        if depth == 0:
            return self.evaluation(board)

        #if its the maximizing turn
        if is_max:
            best = -np.inf
            for move in board.legal_moves:
                board.push(move)
                val = self.alphabeta(board, depth - 1, alpha, beta, False)
                board.pop()
                best = max(best, val)
                alpha = max(alpha, best)
                if beta <= alpha:
                    break  # pruning
            return best
        #if its the minimizing turn
        else:
            best = np.inf
            for move in board.legal_moves:
                board.push(move)
                val = self.alphabeta(board, depth - 1, alpha, beta, True)
                board.pop()
                best = min(best, val)
                beta = min(beta, best)
                if beta <= alpha:
                    # prunimg
                    break  
            return best
