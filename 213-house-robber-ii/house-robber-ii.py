class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        case1 = self.solve(nums[0:-1]) #excluding the last element
        case2 = self.solve(nums[1:]) #excluding the 1st element
        return max(case1,case2)
    
    def solve(self,arr):
        prev2 = 0
        prev1 = 0
        for money in arr:
            curr = max(money + prev2, prev1)
            prev2 = prev1
            prev1 = curr
        return prev1
        