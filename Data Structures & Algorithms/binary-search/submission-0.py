class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        def binary(arr, i, j, t):
            k = (i+j)//2
            if j < i:
                return -1
            if arr[k]== t:
                return k
            elif arr[k]> t:
                return binary(arr, i, k-1, t)
            elif arr[k]< t:
                return binary(arr, k+1, j, t)
            else:
                return -1
        
        return binary(nums, 0, len(nums)-1, target)