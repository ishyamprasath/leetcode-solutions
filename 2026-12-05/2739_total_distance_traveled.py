class Solution:
    def distanceTraveled(self, mainTank: int, additionalTank: int) -> int:
        distance = 0
        while mainTank >= 5 and additionalTank > 0:
            mainTank -= 4
            additionalTank -= 1
            distance += 50
        return distance + mainTank * 10
