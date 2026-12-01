class Solution:
    def countTime(self, time: str) -> int:
        def matches(pattern, value):
            return all(p == "?" or p == v for p, v in zip(pattern, value))

        hours = sum(1 for h in range(24) if matches(time[:2], f"{h:02d}"))
        minutes = sum(1 for m in range(60) if matches(time[3:], f"{m:02d}"))
        return hours * minutes
