class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        left, right = 0, len(nums)-1
        if right == 0:
            return nums[left]
        while left <= right:
            mid = (left+right)//2
            if nums[mid]==nums[mid-1]:
                target = mid -1
            elif mid!= len(nums)-1 and nums[mid]==nums[mid+1]:
                target = mid
            else:
                return nums[mid]
            if target % 2 == 0:
                left = target + 2
            else:
                right = target - 1