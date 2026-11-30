class SpecialStack:

    def __init__(self):
        self.stack = []
        self.mins = []

    def push(self, x):
        self.stack.append(x)
        if not self.mins or x <= self.mins[-1]:
            self.mins.append(x)

    def pop(self):
        if self.stack:
            x = self.stack.pop()
            if x == self.mins[-1]:
                self.mins.pop()

    def peek(self):
        return self.stack[-1] if self.stack else -1

    def isEmpty(self):
        return len(self.stack) == 0

    def getMin(self):
        return self.mins[-1] if self.mins else -1
