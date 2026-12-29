class Solution:
    def numDecodings(self, s: str) -> int:
        mod = 10**9 + 7

        def pairs(a, b):
            if a == '*':
                return 15 if b == '*' else 1 + (b <= '6')
            if b == '*':
                return 9 if a == '1' else 6 if a == '2' else 0
            return int('10' <= a + b <= '26')

        older, previous = 0, 1
        last = '0'
        for char in s:
            singles = 9 if char == '*' else int(char != '0')
            older, previous = previous, (singles * previous + pairs(last, char) * older) % mod
            last = char
        return previous
