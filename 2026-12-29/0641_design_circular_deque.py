from collections import deque

class MyCircularDeque:
    def __init__(self, k: int):
        self.values = deque()
        self.capacity = k

    def insertFront(self, value: int) -> bool:
        if self.isFull():
            return False
        self.values.appendleft(value)
        return True

    def insertLast(self, value: int) -> bool:
        if self.isFull():
            return False
        self.values.append(value)
        return True

    def deleteFront(self) -> bool:
        if self.isEmpty():
            return False
        self.values.popleft()
        return True

    def deleteLast(self) -> bool:
        if self.isEmpty():
            return False
        self.values.pop()
        return True

    def getFront(self) -> int:
        return self.values[0] if self.values else -1

    def getRear(self) -> int:
        return self.values[-1] if self.values else -1

    def isEmpty(self) -> bool:
        return not self.values

    def isFull(self) -> bool:
        return len(self.values) == self.capacity
