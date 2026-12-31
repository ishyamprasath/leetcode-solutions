class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        parent = list(range(len(edges) + 1))

        def find(node):
            while node != parent[node]:
                parent[node] = parent[parent[node]]
                node = parent[node]
            return node

        for a, b in edges:
            left, right = find(a), find(b)
            if left == right:
                return [a, b]
            parent[left] = right
