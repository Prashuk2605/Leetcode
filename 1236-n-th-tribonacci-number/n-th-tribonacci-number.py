class Solution:
    def tribonacci(self, n: int) -> int:
        if n <= 1:
            return n
        if n==2:
            return 1
        
        prev3 = 0
        prev2 = 1
        prev1 = 1
        for i in range(3,n+1):
            curr = prev3 + prev2 + prev1
            prev3 = prev2
            prev2 = prev1
            prev1 = curr
        return prev1
        