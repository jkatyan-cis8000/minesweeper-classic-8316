"""UI layer - handles user interaction and display."""

from typing import List

from ..types import Cell, GameState
from ..service import MinesweeperService
from ..config import DIFFICULTY_CONFIGS
from ..runtime import create_game_for_cli


class MinesweeperUI:
    """UI for Minesweeper game display and interaction."""

    def __init__(self, service: MinesweeperService):
        """Initialize UI with game service."""
        self.service = service

    def display_board(self, board: List[List[Cell]]) -> None:
        """Display the current board state."""
        if not board or not board[0]:
            print("Empty board")
            return

        rows = len(board)
        cols = len(board[0])

        # Print column headers
        print("   " + " ".join(f"{col:2d}" for col in range(cols)))

        # Print separator
        print("   " + "---" * cols)

        # Print rows
        for row_idx, row in enumerate(board):
            cells_str = []
            for cell in row:
                cell_str = self._format_cell(cell)
                cells_str.append(cell_str)
            print(f"{row_idx:2d}| {' '.join(cells_str)}")

    def _format_cell(self, cell: Cell) -> str:
        """Format a single cell for display."""
        if cell.state.value == "covered":
            return "[ ]"
        elif cell.state.value == "flagged":
            return "[F]"
        elif cell.state.value == "revealed":
            if cell.value == -1:
                return "[*]"
            elif cell.value == 0:
                return "[ ]"
            else:
                return f" {cell.value} "
        return "[?]"

    def display_game_state(self, game_state: GameState) -> None:
        """Display current game state."""
        print(f"\n{get_game_state_string(game_state)}")

    def get_user_move(self) -> tuple[str, int, int]:
        """Get user input for a move."""
        move_type = input("Enter move type (R=Reveal, F=Flag): ").strip().upper()
        row = int(input("Enter row: ").strip())
        col = int(input("Enter column: ").strip())
        return move_type, row, col


def get_game_state_string(game_state: GameState) -> str:
    """Convert game state to human-readable string."""
    return {
        GameState.IN_PROGRESS: "Game in progress",
        GameState.WON: "You won!",
        GameState.LOST: "Game over",
        GameState.STARTED: "Game started",
    }.get(game_state, str(game_state))


def create_cli_game(difficulty: str = "beginner") -> None:
    """Create and run a CLI-based Minesweeper game."""
    from ..types import Difficulty

    difficulty_enum = Difficulty(difficulty.lower())
    repo = create_game_for_cli()
    service = MinesweeperService(DIFFICULTY_CONFIGS)
    ui = MinesweeperUI(service)

    board, game_state = service.initialize_game(difficulty_enum)

    while game_state.value == "in_progress":
        ui.display_board(board)
        ui.display_game_state(game_state)

        move_type, row, col = ui.get_user_move()

        if move_type == "R":
            board, game_state = service.reveal(board, row, col)
        elif move_type == "F":
            board = service.flag(board, row, col)

    ui.display_board(board)
    ui.display_game_state(game_state)


if __name__ == "__main__":
    create_cli_game()
