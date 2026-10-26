class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:

        def binary(arr, i, j, t):
            if i > j:
                return i

            k = (i + j) // 2

            if arr[k] == t:
                return k
            elif arr[k] > t:
                return binary(arr, i, k - 1, t)
            else:
                return binary(arr, k + 1, j, t)

        return binary(nums, 0, len(nums) - 1, target)