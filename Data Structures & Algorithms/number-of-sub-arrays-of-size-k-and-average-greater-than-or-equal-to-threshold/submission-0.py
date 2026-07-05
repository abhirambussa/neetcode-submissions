class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        out = 0
        l = 0
        for r in range(k-1,len(arr)):
            if sum(arr[l:r+1])//len(arr[l:r+1]) >= threshold:
                out = out + 1
            l = l + 1
        return out
