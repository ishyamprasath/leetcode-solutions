class Solution:
    def numOfUnplacedFruits(self, fruits: List[int], baskets: List[int]) -> int:
        used = [False] * len(baskets)
        unplaced = 0
        for f in fruits:
            for j in range(len(baskets)):
                if not used[j] and baskets[j] >= f:
                    used[j] = True
                    break
            else:
                unplaced += 1
        return unplaced
