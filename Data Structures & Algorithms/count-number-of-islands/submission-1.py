dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def flood(c, r):
            if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0]) or grid[r][c] == "0":
                return
            
            grid[r][c] = "0"

            for dx, dy in dirs:
                flood(c + dy, r + dx)
            
            
        islands = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1":
                    islands += 1
                    flood(c, r)
        
        return islands