"""Tests for providers module."""

import unittest
from src.providers import RandomProvider


class TestProviders(unittest.TestCase):
    """Test provider implementations."""

    def test_random_provider_int_range(self):
        """randint should return value within range."""
        provider = RandomProvider()
        result = provider.randint(1, 10)
        self.assertGreaterEqual(result, 1)
        self.assertLessEqual(result, 10)

    def test_random_provider_multiple_calls(self):
        """Multiple randint calls should produce values in range."""
        provider = RandomProvider()
        for _ in range(100):
            result = provider.randint(5, 15)
            self.assertGreaterEqual(result, 5)
            self.assertLessEqual(result, 15)

    def test_random_provider_produces_different_values(self):
        """randint should produce different values across calls."""
        provider = RandomProvider()
        results = [provider.randint(1, 100) for _ in range(20)]
        # With range 1-100 and 20 calls, highly likely to get some variety
        unique_values = set(results)
        self.assertGreater(len(unique_values), 1)


if __name__ == "__main__":
    unittest.main()
