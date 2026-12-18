"""Project 2: exhaustive minimax. X starts; terminal games stop immediately."""
from functools import lru_cache

LINES = ((0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6))

def _result(board):
    for a, b, c in LINES:
        if board[a] != '.' and board[a] == board[b] == board[c]:
            return board[a]
    return 'draw' if '.' not in board else None

@lru_cache(maxsize=1)
def legal_states():
    """Generate only states reached by alternating play, stopping at wins."""
    seen = set()
    def visit(board, turn):
        if board in seen:
            return
        seen.add(board)
        if _result(board):
            return
        for i, cell in enumerate(board):
            if cell == '.':
                visit(board[:i] + turn + board[i+1:], 'O' if turn == 'X' else 'X')
    visit('.........', 'X')
    return frozenset(seen)

def validate(board):
    if not isinstance(board, str) or board not in legal_states():
        raise ValueError('Unreachable board: use nine X/O/. cells, X first, stop at a win')
    return 'X' if board.count('X') == board.count('O') else 'O'

def winner(board):
    validate(board)
    return _result(board)

def move(board, index):
    turn = validate(board)
    if _result(board) or type(index) is not int or not 0 <= index < 9 or board[index] != '.':
        raise ValueError('Move must select an empty cell 0..8 in an unfinished game')
    return board[:index] + turn + board[index+1:]

@lru_cache(maxsize=None)
def _value(board):
    """Utility from X's perspective; recursively solve every continuation."""
    result = _result(board)
    if result:
        return {'X': 1, 'O': -1, 'draw': 0}[result]
    turn = 'X' if board.count('X') == board.count('O') else 'O'
    values = [_value(board[:i] + turn + board[i+1:]) for i, c in enumerate(board) if c == '.']
    return max(values) if turn == 'X' else min(values)

def best_move(board):
    turn = validate(board)
    if _result(board):
        raise ValueError('Terminal board has no legal move')
    choices = [i for i, c in enumerate(board) if c == '.']
    return (max if turn == 'X' else min)(choices, key=lambda i: _value(move(board, i)))

if __name__ == '__main__':
    import argparse, json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--board', default='.........')
    args = parser.parse_args()
    try:
        result = winner(args.board)
        print(json.dumps({'board': args.board, 'turn': validate(args.board), 'result': result,
                          'best_move': None if result else best_move(args.board)}))
    except ValueError as error:
        parser.error(str(error))
