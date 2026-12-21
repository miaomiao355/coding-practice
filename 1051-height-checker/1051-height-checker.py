class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        expected = sorted(heights)
        takmatch = 0

        if expected == heights:
            return 0
        else:
            for x, y in zip(heights, expected):
                if x != y:
                    takmatch += 1
        return takmatch