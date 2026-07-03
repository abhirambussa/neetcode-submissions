class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        l = 0
        m = k
        a = 0
        for i in range(len(blocks)):
            if i - l < k:
                if blocks[i]== "W":
                    a = a + 1
                if i - l == k - 1 and a < m:
                    m = a
          
            else:
                if blocks[l]== "W":
                    a = a - 1
                if blocks[i]== "W":
                    a = a + 1
                l = l + 1
                if m > a:
                    m = a
        return m

