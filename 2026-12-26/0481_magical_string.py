class Solution:
    def magicalString(self, n: int) -> int:
        sequence = [1, 2, 2]
        read = 2
        while len(sequence) < n:
            sequence.extend([3 - sequence[-1]] * sequence[read])
            read += 1
        return sequence[:n].count(1)
