from collections import defaultdict
class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        rows=defaultdict(int)
        pairs=0
        n=len(grid)
        for row in grid:
            rows[tuple(row)]+=1
        for col in range(n):
            columns=tuple(grid[r][col] for r in range(n))
            if columns in rows:
                pairs+=rows[columns]
        return pairs
        