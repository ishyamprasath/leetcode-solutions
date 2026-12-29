import re

class Solution:
    def solveEquation(self, equation: str) -> str:
        def terms(side):
            coefficient = constant = 0
            for token in re.findall(r'[+-]?[^+-]+', side):
                if token.endswith('x'):
                    factor = token[:-1]
                    coefficient += int(factor + '1' if factor in ('', '+', '-') else factor)
                else:
                    constant += int(token)
            return coefficient, constant

        left, right = equation.split('=')
        a, b = terms(left)
        c, d = terms(right)
        if a == c:
            return 'Infinite solutions' if b == d else 'No solution'
        return f'x={(d - b) // (a - c)}'
