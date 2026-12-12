class Solution:
    def validateCoupons(self, code: List[str], businessLine: List[str], isActive: List[bool]) -> List[str]:
        order = {"electronics": 0, "grocery": 1, "pharmacy": 2, "restaurant": 3}
        valid = []
        for c, b, a in zip(code, businessLine, isActive):
            if a and b in order and c and all(ch.isalnum() and ch.isascii() or ch == "_" for ch in c):
                valid.append((order[b], c))
        valid.sort()
        return [c for _, c in valid]
