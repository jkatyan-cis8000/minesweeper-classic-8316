import random


class RandomProvider:
    def randint(self, low: int, high: int) -> int:
        return random.randint(low, high)


random_provider = RandomProvider()
