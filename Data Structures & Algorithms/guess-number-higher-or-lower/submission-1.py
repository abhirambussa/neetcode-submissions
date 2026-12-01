# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        def bin (b, c):
            a = (b + c)//2
            if guess(a)==0:
                return a
            elif guess(a)==1:
                return bin(a+1,c)
            else:
                return bin(b, a-1)
        return bin(1,n)

