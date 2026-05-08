from enum import Enum
from typing import Optional
from dataclasses import dataclass


class CellState(Enum):
    COVERED = "covered"
    REVEALED = "revealed"
    FLAGGED = "flagged"


class GameState(Enum):
    STARTED = "started"
    WON = "won"
    LOST = "lost"
    IN_PROGRESS = "in_progress"


class Difficulty(Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    EXPERT = "expert"


@dataclass
class Position:
    row: int
    col: int


@dataclass
class DifficultyConfig:
    rows: int
    cols: int
    mine_count: int


@dataclass
class Cell:
    position: Position
    value: Optional[int]
    state: CellState
