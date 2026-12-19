class Solution {
public:
    string fractionToDecimal(int numerator, int denominator) {
        long long a = abs((long long)numerator), b = abs((long long)denominator);
        string answer = to_string(a / b);
        if (a && ((numerator < 0) != (denominator < 0))) answer.insert(0, "-");
        long long rem = a % b;
        if (!rem) return answer;
        answer += '.';
        unordered_map<long long, size_t> positions;
        while (rem) {
            if (positions.count(rem)) {
                answer.insert(positions[rem], "(");
                answer += ')';
                break;
            }
            positions[rem] = answer.size();
            rem *= 10;
            answer += char('0' + rem / b);
            rem %= b;
        }
        return answer;
    }
};
