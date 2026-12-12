class Solution:
    def totalNumbers(self, digits: List[int]) -> int:
        found = set()
        n = len(digits)
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    if i == j or j == k or i == k:
                        continue
                    if digits[i] == 0 or digits[k] % 2 != 0:
                        continue
                    found.add(digits[i] * 100 + digits[j] * 10 + digits[k])
        return len(found)
