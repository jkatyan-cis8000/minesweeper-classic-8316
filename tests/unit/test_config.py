"""Tests for config module."""

import unittest
from src.config import DIFFICULTY_CONFIGS
from src.types import Difficulty, DifficultyConfig


class TestConfig(unittest.TestCase):
    """Test configuration definitions."""

    def test_difficulty_configs_exist(self):
        """All difficulty configs should exist."""
        self.assertIn(Difficulty.BEGINNER, DIFFICULTY_CONFIGS)
        self.assertIn(Difficulty.INTERMEDIATE, DIFFICULTY_CONFIGS)
        self.assertIn(Difficulty.EXPERT, DIFFICULTY_CONFIGS)

    def test_beginner_config(self):
        """BEGINNER config should have 9x9 grid and 10 mines."""
        config = DIFFICULTY_CONFIGS[Difficulty.BEGINNER]
        self.assertEqual(config.rows, 9)
        self.assertEqual(config.cols, 9)
        self.assertEqual(config.mine_count, 10)

    def test_intermediate_config(self):
        """INTERMEDIATE config should have 16x16 grid and 40 mines."""
        config = DIFFICULTY_CONFIGS[Difficulty.INTERMEDIATE]
        self.assertEqual(config.rows, 16)
        self.assertEqual(config.cols, 16)
        self.assertEqual(config.mine_count, 40)

    def test_expert_config(self):
        """EXPERT config should have 30x16 grid and 99 mines."""
        config = DIFFICULTY_CONFIGS[Difficulty.EXPERT]
        self.assertEqual(config.rows, 16)  # rows=16, cols=30
        self.assertEqual(config.cols, 30)
        self.assertEqual(config.mine_count, 99)

    def test_configs_are_difficulty_config_type(self):
        """All configs should be DifficultyConfig instances."""
        for difficulty, config in DIFFICULTY_CONFIGS.items():
            self.assertIsInstance(config, DifficultyConfig)


if __name__ == "__main__":
    unittest.main()
