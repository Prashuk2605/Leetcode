class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        m,n = len(matrix), len(matrix[0])

        dp = []
        for _ in range(m):
            dp.append([None]*n)
        
        ans = float("inf")
        for c in range(n):
            ans = min(ans,self.dfs(0,c,matrix,m,n,dp))
        
        return ans
    
    def dfs(self,r,c,matrix,m,n,dp):

        if r==m-1:
            return matrix[r][c]
        
        if dp[r][c] is not None:
            return dp[r][c]
        
        min_sum = float("inf")
        directions = [(1,0),(1,-1),(1,1)]
        for dr,dc in directions:
            nr,nc = r+dr, c+dc
            if 0<=nr<m and 0<=nc<n:
                min_sum = min(min_sum, self.dfs(nr,nc,matrix,m,n,dp))
                
        dp[r][c] = matrix[r][c] + min_sum
        return dp[r][c]
       

        
        
                
        
        
        


            