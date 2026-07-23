class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        ans = len(nums) + 1
        s = 0
        l = 0

        for r in range(len(nums)):
            s += nums[r]

            while s >= target:
                ans = min(ans, r - l + 1)
                s -= nums[l]
                l += 1

        if ans == len(nums) + 1:
            return 0

        return ans