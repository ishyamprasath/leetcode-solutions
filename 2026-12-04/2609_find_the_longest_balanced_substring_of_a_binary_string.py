class Solution:
    def findTheLongestBalancedSubstring(self, s: str) -> int:
        runs = []
        for ch in s:
            if runs and runs[-1][0] == ch:
                runs[-1][1] += 1
            else:
                runs.append([ch, 1])
        best = 0
        for i in range(len(runs) - 1):
            if runs[i][0] == '0' and runs[i + 1][0] == '1':
                best = max(best, 2 * min(runs[i][1], runs[i + 1][1]))
        return best
