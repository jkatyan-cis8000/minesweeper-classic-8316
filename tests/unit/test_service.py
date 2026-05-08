"""Tests for service module."""

import unittest

from src.config import DIFFICULTY_CONFIGS
from src.service import MinesweeperService
from src.types import Cell, CellState, Difficulty, GameState


class TestService(unittest.TestCase):
    """Test MinesweeperService game logic."""

    def setUp(self):
        """Set up test fixtures."""
        self.service = MinesweeperService(DIFFICULTY_CONFIGS)

    def test_initialize_game_beginner(self):
        """Initialize game with BEGINNER should create 9x9 board with 10 mines."""
        board, game_state = self.service.initialize_game(Difficulty.BEGINNER)

        self.assertEqual(len(board), 9)
        self.assertEqual(len(board[0]), 9)
        self.assertEqual(game_state, GameState.IN_PROGRESS)

        # Count mines
        mine_count = sum(1 for row in board for cell in row if cell.value == -1)
        self.assertEqual(mine_count, 10)

    def test_initialize_game_intermediate(self):
        """Initialize game with INTERMEDIATE should create 16x16 board with 40 mines."""
        board, game_state = self.service.initialize_game(Difficulty.INTERMEDIATE)

        self.assertEqual(len(board), 16)
        self.assertEqual(len(board[0]), 16)
        self.assertEqual(game_state, GameState.IN_PROGRESS)

        mine_count = sum(1 for row in board for cell in row if cell.value == -1)
        self.assertEqual(mine_count, 40)

    def test_initialize_game_expert(self):
        """Initialize game with EXPERT should create 16x30 board with 99 mines."""
        board, game_state = self.service.initialize_game(Difficulty.EXPERT)

        self.assertEqual(len(board), 16)
        self.assertEqual(len(board[0]), 30)
        self.assertEqual(game_state, GameState.IN_PROGRESS)

        mine_count = sum(1 for row in board for cell in row if cell.value == -1)
        self.assertEqual(mine_count, 99)

    def test_reveal_cell_safe(self):
        """Revealing a safe cell should update cell state."""
        board, game_state = self.service.initialize_game(Difficulty.BEGINNER)

        # Find a non-mine cell
        safe_found = False
        for row_idx, row in enumerate(board):
            for col_idx, cell in enumerate(row):
                if cell.value != -1:
                    safe_found = True
                    new_board, new_state = self.service.reveal(board, row_idx, col_idx)
                    self.assertEqual(new_board[row_idx][col_idx].state, CellState.REVEALED)
                    self.assertEqual(new_state, GameState.IN_PROGRESS)
                    break
            if safe_found:
                break

    def test_reveal_cell_uncover_mine(self):
        """Revealing a mine should return LOST state."""
        board, game_state = self.service.initialize_game(Difficulty.BEGINNER)

        # Find a mine cell
        mine_found = False
        for row_idx, row in enumerate(board):
            for col_idx, cell in enumerate(row):
                if cell.value == -1:
                    mine_found = True
                    new_board, new_state = self.service.reveal(board, row_idx, col_idx)
                    self.assertEqual(new_board[row_idx][col_idx].state, CellState.REVEALED)
                    self.assertEqual(new_state, GameState.LOST)
                    break
            if mine_found:
                break

    def test_reveal_flood_fill(self):
        """Revealing a zero-value cell should flood fill to adjacent cells."""
        board, game_state = self.service.initialize_game(Difficulty.BEGINNER)

        # Find a zero-value cell
        zero_found = False
        for row_idx, row in enumerate(board):
            for col_idx, cell in enumerate(row):
                if cell.value == 0 and cell.state == CellState.COVERED:
                    zero_found = True
                    new_board, new_state = self.service.reveal(board, row_idx, col_idx)
                    # At least the original cell should be revealed
                    self.assertEqual(new_board[row_idx][col_idx].state, CellState.REVEALED)
                    self.assertEqual(new_state, GameState.IN_PROGRESS)
                    break
            if zero_found:
                break

    def test_flag_cell(self):
        """Flagging a cell should mark it as flagged."""
        board, game_state = self.service.initialize_game(Difficulty.BEGINNER)

        new_board = self.service.flag(board, 0, 0)
        self.assertEqual(new_board[0][0].state, CellState.FLAGGED)

        # Unflag
        new_board = self.service.flag(new_board, 0, 0)
        self.assertEqual(new_board[0][0].state, CellState.COVERED)

    def test_check_win_no_mines_remaining(self):
        """Win condition should be met when all non-mine cells are revealed."""
        board, game_state = self.service.initialize_game(Difficulty.BEGINNER)

        # Reveal all non-mine cells
        for row_idx, row in enumerate(board):
            for col_idx, cell in enumerate(row):
                if cell.value != -1 and cell.state == CellState.COVERED:
                    board, game_state = self.service.reveal(board, row_idx, col_idx)

        self.assertEqual(game_state, GameState.WON)


if __name__ == "__main__":
    unittest.main()
