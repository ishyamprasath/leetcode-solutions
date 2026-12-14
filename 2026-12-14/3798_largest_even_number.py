class Solution:
    def largestEven(self, s: str) -> str:
        # Keep everything up to the last '2'; longer strings of 1s/2s are larger.
        last = s.rfind("2")
        return s[:last + 1] if last != -1 else ""
