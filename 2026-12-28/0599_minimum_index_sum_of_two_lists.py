class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        ranks = {name: i for i, name in enumerate(list1)}
        best = float('inf')
        answer = []
        for i, name in enumerate(list2):
            if name not in ranks:
                continue
            score = i + ranks[name]
            if score < best:
                best = score
                answer = []
            if score == best:
                answer.append(name)
        return answer
