class Solution:
    def isOneBitCharacter(self, bits):
        index = 0
        while index < len(bits) - 1:
            index += 1 + bits[index]
        return index == len(bits) - 1
