class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        m,n = len(matrix), len(matrix[0])

        dp = []
        for _ in range(m):
            dp.append([0]*n)
        
        for c in range(n):  #choosing any the element from the first row
            dp[0][c] = matrix[0][c]
        
        for r in range(1,m):
            for c in range(n):
                min_sum = float("inf")
                directions = [(-1,0),(-1,-1),(-1,1)]
                for dr,dc in directions:
                    nr,nc = r+dr, c+dc
                    if 0<=nr<m and 0<=nc<n:
                        min_sum = min(min_sum,dp[nr][nc])
                
                dp[r][c] = matrix[r][c] + min_sum
        return min(dp[-1])

        
        
        


            