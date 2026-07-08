class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        se = set()
        f = 0
        length = 0
        temp = ""
        i = 0
        while i < len(s):
            if s[i] not in se:
                temp = temp + s[i]
                length = length + 1
                f = max(length, f)
                se.add(s[i])
                i = i + 1
            else:
                se.remove(temp[0])
                length = length - 1
                temp = temp[1:]
        return f

