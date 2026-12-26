class Solution:
    def makesquare(self, matchsticks: list[int]) -> bool:
        side, remainder = divmod(sum(matchsticks), 4)
        if remainder or max(matchsticks) > side:
            return False
        sticks = sorted(matchsticks, reverse=True)
        lengths = [0] * 4

        def place(index):
            if index == len(sticks):
                return True
            stick = sticks[index]
            tried = set()
            for i, length in enumerate(lengths):
                if length in tried or length + stick > side:
                    continue
                tried.add(length)
                lengths[i] += stick
                if place(index + 1):
                    return True
                lengths[i] -= stick
            return False

        return place(0)
