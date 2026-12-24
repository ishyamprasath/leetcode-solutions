class Solution:
    def reconstructQueue(self, people: list[list[int]]) -> list[list[int]]:
        queue = []
        for person in sorted(people, key=lambda item: (-item[0], item[1])):
            queue.insert(person[1], person)
        return queue
