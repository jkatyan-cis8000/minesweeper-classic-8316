"""Runtime module - wires the game together and provides entry point."""

from ..service import MinesweeperService
from ..repo import GameRepo
from ..config import DIFFICULTY_CONFIGS
from ..types import Difficulty


def create_game_for_cli() -> GameRepo:
    """Create a GameRepo instance for CLI use."""
    return GameRepo()


def run_game() -> None:
    """Demonstrate the Minesweeper game flow."""
    repo = GameRepo()
    service = MinesweeperService(DIFFICULTY_CONFIGS)

    print("=== Minesweeper Game Demo ===\n")

    # Create a beginner game
    difficulty = Difficulty.BEGINNER
    print(f"Creating new {difficulty.value} game...")
    board, game_state = service.initialize_game(difficulty)
    print(f"Initial state: {game_state.value}")

    # Show board
    print("\nInitial board (first 3 rows shown):")
    for row in board[:3]:
        cells_str = []
        for cell in row[:3]:
            cells_str.append(f"[{cell.position.row},{cell.position.col}:{cell.value}]")
        print("  " + " ".join(cells_str))

    # Reveal some cells
    print("\nRevealing cell at (0, 0)...")
    board, game_state = service.reveal(board, 0, 0)
    print(f"New state: {game_state.value}")

    # Save game
    print("\nSaving game...")
    repo.save_game(difficulty, board, game_state)
    print("Game saved to data/minesweeper_beginner.json")

    # Load game
    print("\nLoading saved game...")
    loaded_board, loaded_state = repo.load_game(difficulty)
    print(f"Loaded state: {loaded_state.value}")

    # Continue game
    print("\nRevealing cell at (1, 1)...")
    board, game_state = service.reveal(board, 1, 1)
    print(f"New state: {game_state.value}")

    # Save final state
    repo.save_game(difficulty, board, game_state)
    print("Game saved again.")

    print("\n=== Demo Complete ===")


if __name__ == "__main__":
    run_game()
