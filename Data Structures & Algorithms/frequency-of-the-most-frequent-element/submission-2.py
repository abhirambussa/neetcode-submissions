class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        if len(nums)==1:
            return 1
        ma = 1
        nums.sort()
        ans = 0
        add = nums[0]+ nums[1]
        l = 0
        r = 1
        while r <len(nums):
            if nums[r]*(r-l+1) - add <=k:
                ma = max(ma, r-l+1)
                if r != len(nums)-1:
                    r = r + 1
                else:
                    break

                add = add + nums[r]
            else:
                l = l + 1
                add = add - nums[l-1]
        return ma


