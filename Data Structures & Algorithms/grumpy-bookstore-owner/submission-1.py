class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        x = 0
        y = 0
        d = 0
        z = 0
        for i in range(len(customers)):
            if i < minutes:
                if grumpy[i]==0:
                    x = x + customers[i]
                y = y + customers[i]
            if grumpy[i]==0:
                z = z + customers[i]
            
        for i in range(len(customers)-minutes+1):
            if i == 0:
                if y-x > d:
                    d = y - x
            else:
                if grumpy[i-1]==0:
                    x = x - customers[i-1]
                if grumpy[i+minutes-1]==0:
                    x = x + customers[i+minutes-1]
                y = y  - customers[i-1] + customers[i+minutes-1]
                if y-x > d:
                    d = y - x
        return z + d
