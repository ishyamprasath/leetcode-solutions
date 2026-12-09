class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        # Shift-and bitset matching: bit j of mask[c] is set when text char c
        # can match sub[j] (equal, or sub[j] may be replaced by c).
        allowed = set((old, new) for old, new in mappings)
        m = len(sub)
        masks = {}
        for c in set(s):
            mask = 0
            for j, ch in enumerate(sub):
                if ch == c or (ch, c) in allowed:
                    mask |= 1 << j
            masks[c] = mask
        goal = 1 << (m - 1)
        state = 0
        for c in s:
            state = ((state << 1) | 1) & masks[c]
            if state & goal:
                return True
        return False
