class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        def binary_search(left, right):
            val = (left+right)//2
            if left == right and val*val != num:
                return False
            if val*val == num:
                return True
            elif val*val > num:
                return binary_search(left, val-1)
            elif val*val < num:
                return binary_search(val+1, right)
        answer = binary_search(0,num)
        return answer
        