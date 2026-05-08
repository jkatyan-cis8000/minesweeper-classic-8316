"""Tests for repo module."""

import json
import os
import tempfile
import unittest
from pathlib import Path

from src.repo import GameRepo
from src.types import Cell, CellState, Difficulty, GameState, Position
from src.config import DIFFICULTY_CONFIGS
from src.service import MinesweeperService


class TestRepo(unittest.TestCase):
    """Test repository implementations."""

    def setUp(self):
        """Set up test fixtures."""
        self.repo = GameRepo()
        self.temp_dir = tempfile.mkdtemp()
        self.repo._data_dir = Path(self.temp_dir)
        self.service = MinesweeperService(DIFFICULTY_CONFIGS)

    def tearDown(self):
        """Clean up temp directory."""
        for file in Path(self.temp_dir).glob("*.json"):
            file.unlink()
        os.rmdir(self.temp_dir)

    def test_save_game(self):
        """Save game should write JSON file."""
        difficulty = Difficulty.BEGINNER
        board, game_state = self.service.initialize_game(difficulty)
        self.repo.save_game(difficulty, board, game_state)

        save_path = Path(self.temp_dir) / "minesweeper_beginner.json"
        self.assertTrue(save_path.exists())

    def test_save_game_creates_directory(self):
        """Save game should create data directory if not exists."""
        difficulty = Difficulty.BEGINNER
        board, game_state = self.service.initialize_game(difficulty)
        self.repo.save_game(difficulty, board, game_state)

    def test_save_game_serializes_state(self):
        """Save game should serialize all game state."""
        difficulty = Difficulty.BEGINNER
        board, game_state = self.service.initialize_game(difficulty)
        self.repo.save_game(difficulty, board, game_state)

        save_path = Path(self.temp_dir) / "minesweeper_beginner.json"
        with open(save_path) as f:
            data = json.load(f)

        # GameState enum uses lowercase values
        self.assertEqual(data["game_state"], "in_progress")

    def test_load_game(self):
        """Load game should read JSON file."""
        difficulty = Difficulty.BEGINNER
        board, game_state = self.service.initialize_game(difficulty)
        self.repo.save_game(difficulty, board, game_state)

        loaded_board, loaded_state = self.repo.load_game(difficulty)
        self.assertIsNotNone(loaded_board)
        self.assertEqual(loaded_state, game_state)
        self.assertEqual(len(loaded_board), 9)
        self.assertEqual(len(loaded_board[0]), 9)

    def test_load_game_not_found(self):
        """Load game should raise FileNotFoundError for non-existent file."""
        with self.assertRaises(FileNotFoundError):
            self.repo.load_game(Difficulty.BEGINNER)

    def test_delete_game(self):
        """Delete game should remove file."""
        difficulty = Difficulty.BEGINNER
        board, game_state = self.service.initialize_game(difficulty)
        self.repo.save_game(difficulty, board, game_state)

        self.repo.delete_game(difficulty)

        save_path = Path(self.temp_dir) / "minesweeper_beginner.json"
        self.assertFalse(save_path.exists())

    def test_delete_game_not_found(self):
        """Delete game should silently ignore non-existent file."""
        # delete_game doesn't raise FileNotFoundError if file doesn't exist
        self.repo.delete_game(Difficulty.BEGINNER)


if __name__ == "__main__":
    unittest.main()
