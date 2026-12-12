class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums)-1
        m = r//2
        while l <= r:
            if target > nums[m]:
                l = m+1
                m = (r-l)//2 + l
            elif target < nums[m]:
                r = m-1
                m = (r-l)//2 + l
            elif target == nums[m]:
                return m
        return -1 
        