class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [0] * len(nums)
        dp[0]=1
        for i in range(len(nums)):
            maxLength = 0
            for j in range(i):
                if nums[j] < nums[i]:
                    maxLength = max(maxLength, dp[j])
            dp[i] = maxLength + 1
        return max(dp)
                
