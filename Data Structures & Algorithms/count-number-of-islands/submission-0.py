class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        DIRECTIONS = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        rows = len(grid)
        cols = len(grid[0])
        
        def sink(r, c):
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == "0":
                return

            grid[r][c] = "0"

            for dr, dc in DIRECTIONS:
                sink(r + dr, c + dc)
        
        count = 0
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    sink(r, c)
                    count += 1
        
        return count
