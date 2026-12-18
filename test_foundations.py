"""Standard-library behavioral tests; run from this directory."""
import unittest
import importlib.util
from pathlib import Path
ROOT = Path(__file__).parent

def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / (name + '.py'))
    if spec is None or not Path(spec.origin).exists():
        return None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

class TicTacToeTests(unittest.TestCase):
    def test_empty_board_is_x_turn(self):
        game = load('tictactoe')
        self.assertIsNotNone(game, 'Tic-Tac-Toe implementation is missing')
        self.assertEqual(game.validate('.........'), 'X')

    def test_illegal_and_terminal_states(self):
        game = load('tictactoe')
        for board in ['XXXOOO...', 'OO.......', 'XXXOO.O..', 'XXXOO.OOX', 'bad', None]:
            with self.subTest(board=board), self.assertRaises(ValueError):
                game.validate(board)
        self.assertEqual(game.winner('XXXOO....'), 'X')
        self.assertEqual(game.winner('XOXXOOOXX'), 'draw')
        with self.assertRaises(ValueError):
            game.best_move('XXXOO....')
        with self.assertRaises(ValueError):
            game.move('X........', 0)
        with self.assertRaises(ValueError):
            game.move('.........', -1)

    def test_minimax_wins_and_blocks(self):
        game = load('tictactoe')
        self.assertEqual(game.best_move('XX.OO....'), 2)
        self.assertEqual(game.best_move('XX..O....'), 2)

    def test_exhaustive_no_loss_both_sides(self):
        game = load('tictactoe')
        totals = {}
        for ai in 'XO':
            outcomes = {'X': 0, 'O': 0, 'draw': 0}
            def walk(board):
                result = game.winner(board)
                if result:
                    outcomes[result] += 1
                    return
                turn = game.validate(board)
                choices = [game.best_move(board)] if turn == ai else [i for i, c in enumerate(board) if c == '.']
                for choice in choices:
                    walk(game.move(board, choice))
            walk('.........')
            self.assertEqual(outcomes['O' if ai == 'X' else 'X'], 0)
            self.assertGreater(sum(outcomes.values()), 1)
            totals[ai] = outcomes
        print('EXHAUSTIVE_AI_OUTCOMES', totals)


if __name__ == '__main__':
    unittest.main(verbosity=2)
