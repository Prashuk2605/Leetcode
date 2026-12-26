class Solution:
    def minInsertions(self, s: str) -> int:
        s2 = s[::-1]
        m,n = len(s),len(s2)
        dp = []
        for _ in range(m+1):
            dp.append([0]*(n+1))
        
        for i in range(1,m+1):
            for j in range(1,n+1):

                if s[i-1] == s2[j-1]:
                    dp[i][j] = 1 + dp[i-1][j-1]
                else:
                    dp[i][j] = max(dp[i][j-1], dp[i-1][j])
        return n - dp[m][n]

        

        

        