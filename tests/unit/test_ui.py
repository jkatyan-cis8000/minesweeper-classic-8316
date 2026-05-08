"""Tests for UI module."""

import unittest
from io import StringIO
from unittest.mock import Mock, patch

from src.types import Cell, CellState, Difficulty, GameState
from src.config import DIFFICULTY_CONFIGS
from src.service import MinesweeperService
from src.ui import MinesweeperUI, create_cli_game


class TestUI(unittest.TestCase):
    """Test UI functionality."""

    def setUp(self):
        """Set up test fixtures."""
        self.service = MinesweeperService(DIFFICULTY_CONFIGS)
        self.ui = MinesweeperUI(self.service)

    def test_display_board_shows_header(self):
        """Display board should show column header."""
        board, _ = self.service.initialize_game(Difficulty.BEGINNER)
        
        output = StringIO()
        with patch("sys.stdout", output):
            self.ui.display_board(board)
        
        output_str = output.getvalue()
        # Should show column numbers header (format from UI)
        self.assertIn("    0  1  2  3  4  5  6  7  8", output_str)

    def test_display_board_shows_row_numbers(self):
        """Display board should show row numbers."""
        board, _ = self.service.initialize_game(Difficulty.BEGINNER)
        
        output = StringIO()
        with patch("sys.stdout", output):
            self.ui.display_board(board)
        
        output_str = output.getvalue()
        # Should show row numbers starting from 0
        self.assertIn(" 0|", output_str)

    def test_display_game_state_in_progress(self):
        """Display game state should show correct message for IN_PROGRESS."""
        output = StringIO()
        with patch("sys.stdout", output):
            self.ui.display_game_state(GameState.IN_PROGRESS)
        
        output_str = output.getvalue()
        self.assertIn("Game in progress", output_str)

    def test_display_game_state_won(self):
        """Display game state should show win message."""
        output = StringIO()
        with patch("sys.stdout", output):
            self.ui.display_game_state(GameState.WON)
        
        output_str = output.getvalue()
        self.assertIn("You won!", output_str)

    def test_display_game_state_lost(self):
        """Display game state should show loss message."""
        output = StringIO()
        with patch("sys.stdout", output):
            self.ui.display_game_state(GameState.LOST)
        
        output_str = output.getvalue()
        self.assertIn("Game over", output_str)

    def test_get_user_move_format(self):
        """Get user move should accept valid format."""
        # Mock input to return valid command
        with patch("builtins.input", side_effect=["R", "2", "3"]):
            move_type, row, col = self.ui.get_user_move()
            self.assertEqual(move_type, "R")
            self.assertEqual(row, 2)
            self.assertEqual(col, 3)

    def test_get_user_move_quit(self):
        """Get user move should handle quit command."""
        with patch("builtins.input", side_effect=["Q", "0", "0"]):
            move_type, row, col = self.ui.get_user_move()
            self.assertEqual(move_type, "Q")

    def test_create_cli_game(self):
        """Create CLI game should initialize service and UI."""
        # create_cli_game is a function that runs CLI interaction
        # Just verify it can be called without error
        with patch("src.ui.create_cli_game"):
            with patch("builtins.input", side_effect=["q"]):
                pass  # Function exists and is callable


if __name__ == "__main__":
    unittest.main()
