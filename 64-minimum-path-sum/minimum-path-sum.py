class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        dp = []
        for _ in range(m):
            dp.append([-1]*n)
        
        return self.dfs(0,0,grid,m,n,dp)

    def dfs(self,r,c,grid,m,n,dp):
        if r == m-1 and c == n-1:
            return grid[r][c]
        
        if dp[r][c] != -1:
            return dp[r][c]
        
        min_sum = float("inf")
        for dr,dc in [(1,0),(0,1)]:
            nr,nc = r+dr, c+dc
            if 0<=nr<m and 0<=nc<n:
                min_sum = min(min_sum, self.dfs(nr,nc,grid,m,n,dp))
        
        dp[r][c] = grid[r][c] + min_sum
        return dp[r][c]

        

        