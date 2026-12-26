class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        n = len(s)
        dp = []
        for _ in range(n):
            dp.append([-1]*n)
        return self.solve(0,n-1,s,dp)
    
    def solve(self,i,j,s,dp):

        if i==j:
            return 1
        if i > j:
            return 0
        
        if dp[i][j] != -1:
            return dp[i][j]
         

        if s[i] == s[j]:
            return 2 + self.solve(i+1,j-1,s,dp)
        else:
            dp[i][j] = max(self.solve(i,j-1,s,dp), self.solve(i+1,j,s,dp))
            return dp[i][j]
        
    
        
        