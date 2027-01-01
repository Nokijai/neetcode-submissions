class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n = len(grid)
        m = len(grid[0])
        def dfs(r , c):
            
            if r >= n or c >= m or r < 0 or c < 0:
                return 
            if grid[r][c] == '0':
                return
            grid[r][c] = '0'
            dfs(r , c + 1)
            dfs(r , c - 1)
            dfs(r + 1 , c)
            dfs(r-1, c)
        count = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == '0':
                    continue

                count += 1
                dfs(r , c)
        return count