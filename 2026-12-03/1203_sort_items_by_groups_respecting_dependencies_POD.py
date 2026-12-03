from typing import List
from collections import defaultdict, deque


class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        # give every ungrouped item its own new group
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        def topo(nodes, edges, indeg):
            order = []
            queue = deque(x for x in nodes if indeg[x] == 0)
            while queue:
                x = queue.popleft()
                order.append(x)
                for y in edges[x]:
                    indeg[y] -= 1
                    if indeg[y] == 0:
                        queue.append(y)
            return order if len(order) == len(nodes) else []

        item_edges = defaultdict(list)
        item_indeg = [0] * n
        group_edges = defaultdict(list)
        group_indeg = [0] * m
        for v in range(n):
            for u in beforeItems[v]:
                item_edges[u].append(v)
                item_indeg[v] += 1
                if group[u] != group[v]:
                    group_edges[group[u]].append(group[v])
                    group_indeg[group[v]] += 1

        item_order = topo(list(range(n)), item_edges, item_indeg)
        group_order = topo(list(range(m)), group_edges, group_indeg)
        if not item_order or not group_order:
            return []

        by_group = defaultdict(list)
        for x in item_order:
            by_group[group[x]].append(x)
        result = []
        for g in group_order:
            result.extend(by_group[g])
        return result
