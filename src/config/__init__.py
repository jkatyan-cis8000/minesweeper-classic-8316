from ..types import Difficulty, DifficultyConfig

DIFFICULTY_CONFIGS = {
    Difficulty.BEGINNER: DifficultyConfig(rows=9, cols=9, mine_count=10),
    Difficulty.INTERMEDIATE: DifficultyConfig(rows=16, cols=16, mine_count=40),
    Difficulty.EXPERT: DifficultyConfig(rows=16, cols=30, mine_count=99),
}
