class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l = 0
        r = k-1
        sol = []
        val = 0
        for i in range(l,r+1):
            val = val + abs(arr[i]- x)
            sol.append(arr[i])
        tv= val
        if r == len(arr)-1:
            return sol
        r = r + 1
        l = l + 1
        while r < len(arr):
            tv = tv - abs(arr[l-1]- x) + abs(arr[r]- x)
            if tv < val:
                sol = arr[l:r+1]
                val = tv
            l = l + 1
            r = r + 1
        return sol


