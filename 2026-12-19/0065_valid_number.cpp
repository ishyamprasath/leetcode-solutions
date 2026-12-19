class Solution {
public:
    bool isNumber(string s) {
        bool digit = false, point = false, exponent = false;
        for (size_t i = 0; i < s.size(); ++i) {
            char c = s[i];
            if (c >= '0' && c <= '9') digit = true;
            else if (c == '+' || c == '-') {
                if (i && s[i - 1] != 'e' && s[i - 1] != 'E') return false;
            } else if (c == '.') {
                if (point || exponent) return false;
                point = true;
            } else if (c == 'e' || c == 'E') {
                if (exponent || !digit) return false;
                exponent = true;
                digit = false;
            } else return false;
        }
        return digit;
    }
};
