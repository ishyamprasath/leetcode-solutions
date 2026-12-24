class Solution:
    def lengthLongestPath(self, input: str) -> int:
        prefix = [0]
        longest = 0
        for line in input.split("\n"):
            depth = len(line) - len(line.lstrip("\t"))
            name = line[depth:]
            length = prefix[depth] + len(name)
            if "." in name:
                longest = max(longest, length)
            else:
                prefix[depth + 1:] = [length + 1]
        return longest
