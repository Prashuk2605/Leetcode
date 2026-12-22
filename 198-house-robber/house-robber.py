class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [-1]*(n+1)
        return self.solve(0,nums,dp)
    
    def solve(self,i,nums,dp):
        if i>= len(nums):
            return 0
        if dp[i] != -1:
            return dp[i]
        else:
            rob_curr = nums[i] + self.solve(i+2,nums,dp)
            skip_curr = self.solve(i+1,nums,dp)
            dp[i] = max(rob_curr,skip_curr)
            return dp[i]
        