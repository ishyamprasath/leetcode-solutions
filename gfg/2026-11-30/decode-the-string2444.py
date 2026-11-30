class Solution:
    def decodedString(self, s):
        stack = []  # (previous string, repeat count)
        current = []
        num = 0
        for ch in s:
            if ch.isdigit():
                num = num * 10 + int(ch)
            elif ch == '[':
                stack.append((current, num))
                current, num = [], 0
            elif ch == ']':
                prev, k = stack.pop()
                prev.append(''.join(current) * k)
                current = prev
            else:
                current.append(ch)
        return ''.join(current)
