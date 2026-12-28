class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        previous = 0
        for i, flower in enumerate(flowerbed):
            following = flowerbed[i + 1] if i + 1 < len(flowerbed) else 0
            if not (previous or flower or following):
                n -= 1
                previous = 1
            else:
                previous = flower
        return n <= 0
