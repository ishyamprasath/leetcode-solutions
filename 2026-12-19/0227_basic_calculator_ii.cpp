class Solution {
public:
    int calculate(string s) {
        long long total = 0, term = 0, number = 0;
        char op = '+';
        s += '+';
        for (char c : s) {
            if (c == ' ') continue;
            if (c >= '0' && c <= '9') {
                number = number * 10 + c - '0';
                continue;
            }
            if (op == '*') term *= number;
            else if (op == '/') term /= number;
            else {
                total += term;
                term = op == '+' ? number : -number;
            }
            op = c;
            number = 0;
        }
        return total + term;
    }
};
