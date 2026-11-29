class Solution:
    def bestHand(self, ranks: list[int], suits: list[str]) -> str:
        if len(set(suits)) == 1:
            return "Flush"
        most = max(ranks.count(r) for r in ranks)
        if most >= 3:
            return "Three of a Kind"
        if most == 2:
            return "Pair"
        return "High Card"
