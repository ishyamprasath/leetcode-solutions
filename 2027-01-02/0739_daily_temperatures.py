class Solution:
    def dailyTemperatures(self, temperatures):
        result = [0] * len(temperatures)
        pending = []
        for i, value in enumerate(temperatures):
            while pending and temperatures[pending[-1]] < value:
                previous = pending.pop()
                result[previous] = i - previous
            pending.append(i)
        return result
