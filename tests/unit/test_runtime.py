"""Tests for runtime module."""

import unittest
from unittest.mock import Mock, patch

from src.runtime import create_game_for_cli, run_game
from src.types import Difficulty, GameState


class TestRuntime(unittest.TestCase):
    """Test runtime functionality."""

    def test_run_game(self):
        """Run game should execute without error."""
        # run_game() takes no arguments and returns None
        # It demonstrates the game flow with hardcoded BEGINNER difficulty
        with patch("builtins.print") as mock_print:
            result = run_game()
        self.assertIsNone(result)
        # Verify expected print statements were called
        mock_print.assert_any_call("=== Minesweeper Game Demo ===\n")
        mock_print.assert_any_call("\n=== Demo Complete ===")

    def test_create_game_for_cli(self):
        """Create game for CLI should return a GameRepo instance."""
        result = create_game_for_cli()
        from src.repo import GameRepo
        self.assertIsInstance(result, GameRepo)


if __name__ == "__main__":
    unittest.main()
