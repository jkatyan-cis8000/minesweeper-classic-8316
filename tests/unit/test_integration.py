"""Integration tests for Minesweeper."""

import json
import unittest
from pathlib import Path
from tempfile import mkdtemp

from src.service import MinesweeperService
from src.repo import GameRepo
from src.config import DIFFICULTY_CONFIGS
from src.types import Difficulty, GameState, Cell, Position, CellState


class TestIntegration(unittest.TestCase):
    """Test integration between layers."""

    def setUp(self):
        """Set up test fixtures."""
        self.repo = GameRepo()
        self.temp_dir = mkdtemp()
        self.repo._data_dir = Path(self.temp_dir)
        self.service = MinesweeperService(DIFFICULTY_CONFIGS)

    def tearDown(self):
        """Clean up temp directory."""
        for file in Path(self.temp_dir).glob("*.json"):
            file.unlink()
        Path(self.temp_dir).rmdir()

    def test_full_game_flow(self):
        """Test full game flow: create, save, load, continue."""
        # Step 1: Initialize a game using the service
        difficulty = Difficulty.BEGINNER
        board, game_state = self.service.initialize_game(difficulty)
        
        # Step 2: Save the game
        self.repo.save_game(difficulty, board, game_state)

        # Step 3: Load the game
        loaded_board, loaded_state = self.repo.load_game(difficulty)
        self.assertIsNotNone(loaded_board)
        self.assertEqual(loaded_state, game_state)
        self.assertEqual(len(loaded_board), 9)
        self.assertEqual(len(loaded_board[0]), 9)

        # Step 4: Continue game by revealing a cell
        revealed_board, new_state = self.service.reveal(loaded_board, 0, 0)
        
        # Step 5: Save the continued game and reload
        self.repo.save_game(difficulty, revealed_board, new_state)
        reloaded_board, reloaded_state = self.repo.load_game(difficulty)
        self.assertEqual(len(reloaded_board), 9)
        self.assertEqual(reloaded_board[0][0].state, CellState.REVEALED)

    def test_save_load_consistency(self):
        """Test that save/load preserves all game state."""
        difficulty = Difficulty.INTERMEDIATE
        board, game_state = self.service.initialize_game(difficulty)
        
        # Save
        self.repo.save_game(difficulty, board, game_state)

        # Load
        loaded_board, loaded_state = self.repo.load_game(difficulty)

        # Verify board dimensions and state match
        self.assertEqual(len(loaded_board), 16)
        self.assertEqual(len(loaded_board[0]), 16)
        self.assertEqual(loaded_state, game_state)

    def test_delete_game_removes_persistence(self):
        """Test that deleting a game removes the persisted data."""
        difficulty = Difficulty.BEGINNER
        board, game_state = self.service.initialize_game(difficulty)
        self.repo.save_game(difficulty, board, game_state)

        # Verify file exists
        save_path = Path(self.temp_dir) / "minesweeper_beginner.json"
        self.assertTrue(save_path.exists())

        # Delete
        self.repo.delete_game(difficulty)

        # Verify file is gone
        self.assertFalse(save_path.exists())

        # Verify load raises FileNotFoundError
        with self.assertRaises(FileNotFoundError):
            self.repo.load_game(difficulty)


if __name__ == "__main__":
    unittest.main()
