class Solution:
    def numberOfAlternatingGroups(self, colors: List[int]) -> int:
        n = len(colors)
        count = 0
        for i in range(n):
            left = colors[i - 1]
            right = colors[(i + 1) % n]
            if colors[i] != left and colors[i] != right:
                count += 1
        return count
