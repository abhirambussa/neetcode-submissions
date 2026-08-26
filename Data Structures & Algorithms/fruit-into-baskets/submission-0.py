class Solution:
    def totalFruit(self, fruits: List[int]) -> int:

        d = {}
        left = 0
        ans = 0

        for right in range(len(fruits)):

            # Add fruit to dictionary
            if fruits[right] not in d:
                d[fruits[right]] = 1
            else:
                d[fruits[right]] += 1

            # More than 2 types
            while len(d) > 2:

                d[fruits[left]] -= 1

                if d[fruits[left]] == 0:
                    del d[fruits[left]]

                left += 1

            # Current valid window
            ans = max(ans, right - left + 1)

        return ans