class Solution:
    def buttonWithLongestTime(self, events: List[List[int]]) -> int:
        best_index, best_time = events[0][0], events[0][1]
        for i in range(1, len(events)):
            index = events[i][0]
            duration = events[i][1] - events[i - 1][1]
            if duration > best_time or (duration == best_time and index < best_index):
                best_index, best_time = index, duration
        return best_index
