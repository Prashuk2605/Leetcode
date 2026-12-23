class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        m,n = len(matrix), len(matrix[0])

        for r in range(1,m):
            for c in range(n):
                min_sum = float("inf")
                directions = [(-1,0),(-1,-1),(-1,1)]
                for dr,dc in directions:
                    nr,nc = r+dr, c+dc
                    if 0<=nr<m and 0<=nc<n:
                        min_sum = min(min_sum, matrix[nr][nc])
                
                matrix[r][c] += min_sum
        return min(matrix[-1])
       


       
        
        

        
        
                
        
        
        


            