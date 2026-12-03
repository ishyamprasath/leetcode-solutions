# GFG 160: https://www.geeksforgeeks.org/problems/maximum-xor-with-an-element-from-array/1
class Solution:
    def maxXor(self, arr, queries):
        arr = sorted(arr)
        order = sorted(range(len(queries)), key=lambda i: queries[i][1])
        trie = [[-1, -1]]
        res = [-1] * len(queries)
        j = 0
        for i in order:
            x, m = queries[i]
            while j < len(arr) and arr[j] <= m:
                node = 0
                for b in range(29, -1, -1):
                    bit = arr[j] >> b & 1
                    if trie[node][bit] < 0:
                        trie.append([-1, -1])
                        trie[node][bit] = len(trie) - 1
                    node = trie[node][bit]
                j += 1
            if j:
                node = 0
                best = 0
                for b in range(29, -1, -1):
                    bit = x >> b & 1
                    if trie[node][bit ^ 1] >= 0:
                        best |= 1 << b
                        node = trie[node][bit ^ 1]
                    else:
                        node = trie[node][bit]
                res[i] = best
        return res
