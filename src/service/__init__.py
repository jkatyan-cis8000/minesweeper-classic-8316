"""Service layer - contains game logic and rules."""

from typing import Optional

from ..types import Cell, GameState, Difficulty, Position, DifficultyConfig, CellState
from ..config import DIFFICULTY_CONFIGS
from ..providers import random_provider


class MinesweeperService:
    """Service for Minesweeper game logic."""

    def __init__(self, difficulty_configs: dict[Difficulty, DifficultyConfig]):
        """Initialize service with difficulty configurations."""
        self.difficulty_configs = difficulty_configs

    def initialize_game(self, difficulty: Difficulty) -> tuple[list[list[Cell]], GameState]:
        """Initialize a new game board with the given difficulty."""
        config = self.difficulty_configs[difficulty]

        # Create empty board
        board: list[list[Cell]] = []
        for row in range(config.rows):
            row_cells: list[Cell] = []
            for col in range(config.cols):
                cell = Cell(
                    position=Position(row=row, col=col),
                    value=None,
                    state=CellState.COVERED,
                )
                row_cells.append(cell)
            board.append(row_cells)

        # Place mines randomly
        mines_placed = 0
        while mines_placed < config.mine_count:
            row = random_provider.randint(0, config.rows - 1)
            col = random_provider.randint(0, config.cols - 1)
            cell = board[row][col]

            if cell.value != -1:
                cell.value = -1
                mines_placed += 1

        # Calculate cell values (number of adjacent mines)
        for row in range(config.rows):
            for col in range(config.cols):
                if board[row][col].value != -1:
                    board[row][col].value = self._count_adjacent_mines(board, row, col)

        return board, GameState.IN_PROGRESS

    def _count_adjacent_mines(self, board: list[list[Cell]], row: int, col: int) -> int:
        """Count mines adjacent to the given cell."""
        count = 0
        rows = len(board)
        cols = len(board[0]) if rows > 0 else 0

        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                nr, nc = row + dr, col + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    if board[nr][nc].value == -1:
                        count += 1

        return count

    def reveal(
        self, board: list[list[Cell]], row: int, col: int
    ) -> tuple[list[list[Cell]], GameState]:
        """Reveal a cell and return updated board and game state."""
        rows = len(board)
        cols = len(board[0]) if rows > 0 else 0

        if not (0 <= row < rows and 0 <= col < cols):
            return board, GameState.IN_PROGRESS

        cell = board[row][col]
        if cell.state == CellState.REVEALED or cell.state == CellState.FLAGGED:
            return board, GameState.IN_PROGRESS

        cell.state = CellState.REVEALED

        # If it's a mine, game over
        if cell.value == -1:
            return board, GameState.LOST

        # If it's a zero, reveal all adjacent cells (flood fill)
        if cell.value == 0:
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    if dr == 0 and dc == 0:
                        continue
                    nr, nc = row + dr, col + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        _, new_state = self.reveal(board, nr, nc)
                        if new_state != GameState.IN_PROGRESS:
                            return board, new_state

        # Check for win condition
        if self._check_win(board):
            return board, GameState.WON

        return board, GameState.IN_PROGRESS

    def flag(self, board: list[list[Cell]], row: int, col: int) -> list[list[Cell]]:
        """Toggle flag on a cell."""
        rows = len(board)
        cols = len(board[0]) if rows > 0 else 0

        if not (0 <= row < rows and 0 <= col < cols):
            return board

        cell = board[row][col]
        if cell.state == CellState.COVERED:
            cell.state = CellState.FLAGGED
        elif cell.state == CellState.FLAGGED:
            cell.state = CellState.COVERED

        return board

    def _check_win(self, board: list[list[Cell]]) -> bool:
        """Check if all non-mine cells are revealed."""
        for row in board:
            for cell in row:
                if cell.value != -1 and cell.state != CellState.REVEALED:
                    return False
        return True


def get_game_state_string(game_state: GameState) -> str:
    """Convert game state to human-readable string."""
    return {
        GameState.IN_PROGRESS: "Game in progress",
        GameState.WON: "You won!",
        GameState.LOST: "Game over",
        GameState.STARTED: "Game started",
    }.get(game_state, str(game_state))
