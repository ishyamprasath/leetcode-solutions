class Solution:
    def nthSuperUglyNumber(self, n: int, primes: list[int]) -> int:
        values = [1] * n
        index = [0] * len(primes)
        next_value = primes[:]
        for i in range(1, n):
            value = min(next_value)
            values[i] = value
            for j, prime in enumerate(primes):
                if next_value[j] == value:
                    index[j] += 1
                    next_value[j] = prime * values[index[j]]
        return values[-1]
