# GFG 160: https://www.geeksforgeeks.org/problems/get-max-from-stack/1
class SpecialStack:
    def __init__(self):
        self.st = []
        self.mx = []
    def push(self, x):
        self.st.append(x)
        self.mx.append(max(x, self.mx[-1]) if self.mx else x)
    def pop(self):
        if self.st:
            self.mx.pop()
            self.st.pop()
    def peek(self):
        return self.st[-1] if self.st else -1
    def isEmpty(self):
        return not self.st
    def getMax(self):
        return self.mx[-1] if self.mx else -1
