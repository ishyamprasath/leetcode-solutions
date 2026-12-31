class Solution:
    def constructArray(self, n: int, k: int) -> list[int]:
        result = list(range(1, n - k))
        low, high = n - k, n
        while low <= high:
            result.append(low)
            low += 1
            if low <= high:
                result.append(high)
                high -= 1
        return result
