class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        l, r = 0, len(nums)-1
        if len(nums) == 1:
            return 0
        while l <= r:
            t = (l+r)//2
            if t==0:
                if nums[t+1]> nums[t]:
                    l = t + 1
                else:
                    return t
            elif t == len(nums)-1:
                if nums[t-1]> nums[t]:
                    r = t -1
                else:
                    return t
            else:
                if nums[t]> nums[t-1] and nums[t]> nums[t+1]:
                    return t
                else:
                    if nums[t+1]> nums[t-1]:
                        l = t + 1
                    else:
                        r = t - 1