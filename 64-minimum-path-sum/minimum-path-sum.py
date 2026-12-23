class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        dp = []
        for _ in range(m):
            dp.append([0]*n)
        
        dp[0][0] = grid[0][0]
        for r in range(1,m):
            dp[r][0] = grid[r][0] + dp[r-1][0]
        for c in range(1,n):
            dp[0][c] = grid[0][c] + dp[0][c-1]
        
        for r in range(1,m):
            for c in range(1,n):
                dp[r][c] = grid[r][c] + min(dp[r-1][c], dp[r][c-1])
        
        return dp[m-1][n-1]
        
        