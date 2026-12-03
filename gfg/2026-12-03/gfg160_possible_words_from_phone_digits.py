# GFG 160: https://www.geeksforgeeks.org/problems/possible-words-from-phone-digits-1587115620/1
class Solution:
    def possibleWords(self, arr):
        m = {2: "abc", 3: "def", 4: "ghi", 5: "jkl", 6: "mno", 7: "pqrs", 8: "tuv", 9: "wxyz"}
        letters = [m[d] for d in arr if d in m]
        if not letters:
            return []
        res = [""]
        for chars in letters:
            res = [w + c for w in res for c in chars]
        return res
