class Solution {
public:
    vector<int> diffWaysToCompute(string expression) {
        vector<int> result;
        for (int i = 0; i < expression.size(); ++i) {
            char op = expression[i];
            if (op != '+' && op != '-' && op != '*') continue;
            auto left = diffWaysToCompute(expression.substr(0, i));
            auto right = diffWaysToCompute(expression.substr(i + 1));
            for (int a : left) for (int b : right) {
                if (op == '+') result.push_back(a + b);
                else if (op == '-') result.push_back(a - b);
                else result.push_back(a * b);
            }
        }
        if (result.empty()) result.push_back(stoi(expression));
        return result;
    }
};
