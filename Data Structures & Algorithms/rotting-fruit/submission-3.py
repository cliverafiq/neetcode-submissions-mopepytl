from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        DIRECTIONS = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        rows = len(grid)
        cols = len(grid[0])
                
        rotten = []
        fresh = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    rotten.append([r, c])
                elif grid[r][c] == 1:
                    fresh += 1
        mins = 0

        q = deque(rotten)
        mins = 0
        while q and fresh > 0:
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in DIRECTIONS:
                    nr, nc = r + dr, c + dc
                    if nr >= 0 and nr < rows and nc >= 0 and nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        q.append((nr, nc))
                        fresh -= 1
            mins += 1


        return mins if fresh == 0 else -1







        