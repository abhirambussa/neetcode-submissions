class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        nums.sort()
        left = 0
        diff = -1
        for i in range(k-1,len(nums)):
            if diff == -1:
                diff = nums[i]-nums[left]
                
            else:
                if diff > nums[i]- nums[left]:
                    diff = nums[i]- nums[left]
            left += 1
        return diff