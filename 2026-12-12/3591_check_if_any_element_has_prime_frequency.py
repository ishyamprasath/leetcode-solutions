class Solution:
    def checkPrimeFrequency(self, nums: List[int]) -> bool:
        def is_prime(x):
            if x < 2:
                return False
            return all(x % d for d in range(2, int(x ** 0.5) + 1))
        return any(is_prime(f) for f in Counter(nums).values())
