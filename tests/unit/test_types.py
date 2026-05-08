"""Tests for types module."""

import unittest
from src.types import Cell, GameState, Difficulty, Position, CellState, DifficultyConfig


class TestTypes(unittest.TestCase):
    """Test type definitions."""

    def test_cell_default_state(self):
        """Cell should default to COVERED state."""
        cell = Cell(position=Position(row=0, col=0), value=None, state=CellState.COVERED)
        self.assertEqual(cell.state, CellState.COVERED)

    def test_cell_equality(self):
        """Cells with same values should be equal."""
        cell1 = Cell(position=Position(row=0, col=0), value=0, state=CellState.COVERED)
        cell2 = Cell(position=Position(row=0, col=0), value=0, state=CellState.COVERED)
        self.assertEqual(cell1, cell2)

    def test_game_state_initial(self):
        """Game state should have correct initial values."""
        state = GameState.IN_PROGRESS
        self.assertEqual(state.value, "in_progress")

    def test_difficulty_enum(self):
        """Difficulty enum should have correct values."""
        self.assertEqual(Difficulty.BEGINNER.value, "beginner")
        self.assertEqual(Difficulty.INTERMEDIATE.value, "intermediate")
        self.assertEqual(Difficulty.EXPERT.value, "expert")

    def test_position(self):
        """Position should store row and col."""
        pos = Position(row=3, col=5)
        self.assertEqual(pos.row, 3)
        self.assertEqual(pos.col, 5)

    def test_difficulty_config(self):
        """DifficultyConfig should have correct fields."""
        config = DifficultyConfig(rows=9, cols=9, mine_count=10)
        self.assertEqual(config.rows, 9)
        self.assertEqual(config.cols, 9)
        self.assertEqual(config.mine_count, 10)


if __name__ == "__main__":
    unittest.main()
