class Solution:
    def isCycle(self, adj: list) -> bool:
        n = len(adj)
        visited = [False] * n
        for start in range(n):
            if visited[start]:
                continue
            visited[start] = True
            stack = [(start, -1)]
            while stack:
                node, parent = stack.pop()
                skipped_parent = False
                for nxt in adj[node]:
                    if nxt == parent and not skipped_parent:
                        skipped_parent = True
                        continue
                    if visited[nxt]:
                        return True
                    visited[nxt] = True
                    stack.append((nxt, node))
        return False
