class Solution:
    def longestStringChain(self, words):
        best = {}
        answer = 0
        for w in sorted(set(words), key=len):
            length = 1
            for i in range(len(w)):
                prev = w[:i] + w[i + 1:]
                if prev in best and best[prev] + 1 > length:
                    length = best[prev] + 1
            best[w] = length
            if length > answer:
                answer = length
        return answer
