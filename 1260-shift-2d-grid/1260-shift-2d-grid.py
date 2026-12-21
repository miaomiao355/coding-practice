from collections import deque
class Solution:
    def shiftGrid(self, grid: list[list[int]], k: int) -> list[list[int]]:
        flatten = deque()

        for outer in grid:
            for inner in outer:
                flatten.append(inner)
        flatten.rotate(k)   
        arr = list(flatten)
        n = len(grid[0])
        result = []

        for i in range(0, len(arr), n):
            result.append(arr[i:i+n])
        return result