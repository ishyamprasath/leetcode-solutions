class Solution:
    def findCircleNum(self, isConnected: list[list[int]]) -> int:
        visited = set()
        provinces = 0
        for city in range(len(isConnected)):
            if city in visited:
                continue
            provinces += 1
            visited.add(city)
            stack = [city]
            while stack:
                for other, connected in enumerate(isConnected[stack.pop()]):
                    if connected and other not in visited:
                        visited.add(other)
                        stack.append(other)
        return provinces
