class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        graph = defaultdict(list)
        balance = defaultdict(int)
        for start, end in pairs:
            graph[start].append(end)
            balance[start] += 1
            balance[end] -= 1

        # Start of the Eulerian path: node with out-degree - in-degree == 1, else any node.
        source = pairs[0][0]
        for node, diff in balance.items():
            if diff == 1:
                source = node
                break

        # Iterative Hierholzer's algorithm.
        stack = [source]
        path = []
        while stack:
            node = stack[-1]
            if graph[node]:
                stack.append(graph[node].pop())
            else:
                path.append(stack.pop())
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
