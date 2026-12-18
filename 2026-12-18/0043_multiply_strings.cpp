class Solution {
public:
    string multiply(string num1, string num2) {
        int m = num1.size(), n = num2.size();
        vector<int> digits(m + n);
        for (int i = m - 1; i >= 0; --i) {
            for (int j = n - 1; j >= 0; --j) {
                int value = digits[i + j + 1] + (num1[i] - '0') * (num2[j] - '0');
                digits[i + j + 1] = value % 10;
                digits[i + j] += value / 10;
            }
        }
        string result;
        for (int digit : digits)
            if (digit || !result.empty()) result += char('0' + digit);
        return result.empty() ? "0" : result;
    }
};
