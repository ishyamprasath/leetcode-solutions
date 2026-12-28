from fractions import Fraction
import re

class Solution:
    def fractionAddition(self, expression: str) -> str:
        total = sum(map(Fraction, re.findall(r'[+-]?\d+/\d+', expression)), Fraction())
        return f'{total.numerator}/{total.denominator}'
