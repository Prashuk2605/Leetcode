class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])

        if obstacleGrid[0][0] == 1 or obstacleGrid[m-1][n-1] == 1:
            return 0

        dp = []
        for _ in range(m):
            dp.append([-1]*n)
            
        return self.dfs(0,0,m,n,obstacleGrid,dp)
    
    def dfs(self,r,c,m,n,obstacleGrid,dp):

        if r == m-1 and c == n-1:
                return 1
        if dp[r][c] != -1:
            return dp[r][c]
        
        directions = [(0,1),(1,0)]
        count = 0
        
        for dr, dc in directions:
            nr,nc = r+dr, c+dc
            if 0<=nr<m and 0<=nc<n and obstacleGrid[nr][nc] != 1:
                count += self.dfs(nr,nc,m,n,obstacleGrid,dp)
        dp[r][c] = count
        return count
        
                    
        

            
           


            
        