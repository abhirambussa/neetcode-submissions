class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        out = 0
        l = 0
        t = threshold * k
        s = sum(arr[0:k])
        for r in range(k-1,len(arr)):
            if l == 0 and s>= t:
                out = out + 1
            elif l > 0:
                s = s - arr[l-1] + arr[r]
                if s >= t:
                    out = out + 1
            l = l + 1

        return out
