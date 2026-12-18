"""Additional characterization of unchanged APIs; no new production behavior."""
import itertools
import unittest
import tictactoe as game

class PortableGameTests(unittest.TestCase):
    def test_every_board_reachable_or_rejected(self):
        lines = ((0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6))
        reachable = set()
        def terminal(b):
            wins = {b[a] for a,c,d in lines if b[a] != '.' and b[a] == b[c] == b[d]}
            self.assertLessEqual(len(wins), 1)
            return next(iter(wins)) if wins else ('draw' if '.' not in b else None)
        def expand(b, turn):
            if b in reachable:
                return
            reachable.add(b)
            if terminal(b):
                return
            for i, cell in enumerate(b):
                if cell == '.':
                    expand(b[:i]+turn+b[i+1:], 'O' if turn == 'X' else 'X')
        expand('.........', 'X')
        self.assertEqual(reachable, game.legal_states())
        for b in reachable:
            self.assertEqual(game.winner(b), terminal(b))
        rejected = 0
        for cells in itertools.product('XO.', repeat=9):
            b = ''.join(cells)
            if b not in reachable:
                with self.assertRaises(ValueError):
                    game.validate(b)
                rejected += 1
        print('BOARD_ACCOUNTING', {'reachable': len(reachable), 'rejected': rejected})

    def test_move_rejects_bool_and_wrong_index_types(self):
        for index in [True, False, 1.0, '1', 9, None]:
            with self.subTest(index=index), self.assertRaises(ValueError):
                game.move('.........', index)
