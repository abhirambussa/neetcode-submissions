class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        a = dict()
        b = dict()
        if len(s1)> len(s2):
            return False
        for i in range(len(s1)):
            if s2[i] in b:
                b[s2[i]] = b[s2[i]]+ 1
            else:
                b[s2[i]] = 1
            if s1[i] in a:
                a[s1[i]] = a[s1[i]]+ 1
            else:
                a[s1[i]] = 1
        for i in range(len(s2)-len(s1)+1):
            if i == 0:
                if a == b:
                    return True
            else:
                if s2[i + len(s1)-1] in b:
                    b[s2[i + len(s1)-1]] = b[s2[i + len(s1)-1]] + 1
                else:
                    b[s2[i + len(s1)-1]] = 1
                if s2[i-1] in b:
                    b[s2[i-1]] = b[s2[i-1]]-1
                    if b[s2[i-1]] == 0:
                        del b[s2[i-1]]
                if a == b:
                    return True
        return False
            
        