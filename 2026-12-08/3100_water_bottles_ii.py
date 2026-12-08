class Solution:
    def maxBottlesDrunk(self, numBottles: int, numExchange: int) -> int:
        drunk = 0
        full, empty = numBottles, 0
        while full > 0:
            drunk += full
            empty += full
            full = 0
            while empty >= numExchange:
                empty -= numExchange
                full += 1
                numExchange += 1
        return drunk
