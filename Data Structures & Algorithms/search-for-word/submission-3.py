class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        DIRECTIONS = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        rows = len(board)
        cols = len(board[0])

        found = set()

        def dfs(r, c, curr):
            if curr == len(word):
                return True
            elif 0 <= r < rows and 0 <= c < cols and board[r][c] == word[curr] and (r, c) not in found:
                found.add((r, c))
                for dr, dc in DIRECTIONS:
                    if dfs(r + dr, c + dc, curr + 1):
                        return True
                found.remove((r, c))
            return False
                

        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True
        return False
        
    