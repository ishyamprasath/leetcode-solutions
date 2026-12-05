class Solution:
    def splitWordsBySeparator(self, words: List[str], separator: str) -> List[str]:
        result = []
        for w in words:
            for part in w.split(separator):
                if part:
                    result.append(part)
        return result
