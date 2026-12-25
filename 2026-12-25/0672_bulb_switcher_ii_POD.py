class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        # The four button masks repeat every six bulbs.
        states = set()
        for mask in range(16):
            used = mask.bit_count()
            if used > presses or (presses - used) % 2:
                continue
            state = 0
            for bulb in range(1, min(n, 6) + 1):
                affected = 1 | (2 if bulb % 2 == 0 else 4)
                if bulb % 3 == 1:
                    affected |= 8
                state = (state << 1) | ((mask & affected).bit_count() % 2)
            states.add(state)
        return len(states)
