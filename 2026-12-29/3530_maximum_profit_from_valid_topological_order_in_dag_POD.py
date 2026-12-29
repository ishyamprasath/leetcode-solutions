class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        prerequisites = [0] * n
        connected = 0
        for source, target in edges:
            prerequisites[target] |= 1 << source
            connected |= (1 << source) | (1 << target)

        # Unconstrained nodes can always appear in ascending score order.
        isolated = sorted((i for i in range(n) if not (connected >> i) & 1), key=score.__getitem__)
        full = (1 << n) - 1
        best = [-1] * (full + 1)
        best[0] = 0
        for used in range(full):
            profit = best[used]
            if profit < 0:
                continue
            position = used.bit_count() + 1
            candidates = connected & ~used
            for node in isolated:
                if not used & (1 << node):
                    candidates |= 1 << node
                    break
            while candidates:
                bit = candidates & -candidates
                candidates ^= bit
                node = bit.bit_length() - 1
                if prerequisites[node] & ~used:
                    continue
                new_mask = used | bit
                new_profit = profit + position * score[node]
                if new_profit > best[new_mask]:
                    best[new_mask] = new_profit
        return best[full]
