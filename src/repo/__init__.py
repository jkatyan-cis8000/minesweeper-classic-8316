import json
from pathlib import Path

from ..types import Cell, GameState, Difficulty, DifficultyConfig, Position, CellState


class GameRepo:
    """Repository for persisting Minesweeper game state."""

    def __init__(self, data_dir: str = "data"):
        """Initialize repository with data directory path."""
        self._data_dir = Path(data_dir)
        self._data_dir.mkdir(parents=True, exist_ok=True)

    def _get_filepath(self, difficulty: Difficulty) -> Path:
        """Get file path for saved game."""
        return self._data_dir / f"minesweeper_{difficulty.value}.json"

    def save_game(
        self, difficulty: Difficulty, board: list[list[Cell]], game_state: GameState
    ) -> None:
        """Save game state to JSON file."""
        filepath = self._get_filepath(difficulty)

        game_data = {
            "difficulty": difficulty.value,
            "board": [
                [
                    {
                        "position": {"row": cell.position.row, "col": cell.position.col},
                        "value": cell.value,
                        "state": cell.state.value,
                    }
                    for cell in row
                ]
                for row in board
            ],
            "game_state": game_state.value,
        }

        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(game_data, f, indent=2)

    def load_game(self, difficulty: Difficulty) -> tuple[list[list[Cell]], GameState]:
        """Load game state from JSON file."""
        filepath = self._get_filepath(difficulty)

        if not filepath.exists():
            raise FileNotFoundError(f"No saved game found for difficulty: {difficulty.value}")

        with open(filepath, "r", encoding="utf-8") as f:
            game_data = json.load(f)

        board = [
            [
                Cell(
                    position=Position(row=cell_data["position"]["row"], col=cell_data["position"]["col"]),
                    value=cell_data["value"],
                    state=CellState(cell_data["state"]),
                )
                for cell_data in row
            ]
            for row in game_data["board"]
        ]
        game_state = GameState(game_data["game_state"])

        return board, game_state

    def delete_game(self, difficulty: Difficulty) -> None:
        """Delete saved game file."""
        filepath = self._get_filepath(difficulty)
        if filepath.exists():
            filepath.unlink()
