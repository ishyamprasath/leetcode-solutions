class Solution:
    def exclusiveTime(self, n: int, logs: list[str]) -> list[int]:
        totals = [0] * n
        stack = []
        previous = 0
        for log in logs:
            name, event, stamp = log.split(':')
            time = int(stamp)
            if event == 'start':
                if stack:
                    totals[stack[-1]] += time - previous
                stack.append(int(name))
                previous = time
            else:
                totals[stack.pop()] += time - previous + 1
                previous = time + 1
        return totals
