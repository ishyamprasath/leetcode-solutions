class Solution:
    def hardestWorker(self, n: int, logs: list[list[int]]) -> int:
        best_id, best_time = -1, -1
        prev = 0
        for emp, leave in logs:
            duration = leave - prev
            prev = leave
            if duration > best_time or (duration == best_time and emp < best_id):
                best_id, best_time = emp, duration
        return best_id
