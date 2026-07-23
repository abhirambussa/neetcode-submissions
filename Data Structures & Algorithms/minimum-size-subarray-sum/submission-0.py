class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        ans = len(nums) + 1
        s = nums[0]
        l = 0
        if s >= target:
            return 1
        r = 0
        while r < len(nums) and l <= r:
            if s >= target and r >0:
                ans = min(r-l+1, ans)
                s = s - nums[l]
                if l < r:
                    l = l + 1
                else:
                    return 1
            else:
                r = r + 1
                if r < len(nums):
                    s = s + nums[r]
        if ans == len(nums)+1:
            return 0
        return ans
            
