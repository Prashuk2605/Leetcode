class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)
        prev2  = 0
        prev = 0
        for i in range(2,n+1):
            one_step = prev + cost[i-1]
            two_step = prev2 + cost[i-2]
            curr = min(one_step, two_step)
            prev2 = prev
            prev = curr
        return curr
        
        