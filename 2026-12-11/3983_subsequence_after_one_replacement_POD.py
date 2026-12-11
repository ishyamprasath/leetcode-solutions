class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        # left[i]: earliest index in t where s[i] can be matched,
        # after matching s[0..i-1] greedily from the left (-1 if impossible)
        left = [-1] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            left[i] = j
            j += 1

        if left[n - 1] != -1:
            return True  # s is already a subsequence of t

        # right[i]: latest index in t where s[i] can be matched,
        # after matching s[i+1..n-1] greedily from the right (m if impossible)
        right = [m] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            right[i] = j
            j -= 1

        # Replace s[i]: the part before must match before some position p,
        # and the part after must match after p.
        for i in range(n):
            if i > 0 and left[i - 1] == -1:
                continue
            if i < n - 1 and right[i + 1] == m:
                continue
            before = left[i - 1] if i > 0 else -1
            after = right[i + 1] if i < n - 1 else m
            if after - before >= 2:
                return True
        return False
