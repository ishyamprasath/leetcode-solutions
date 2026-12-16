class Solution {
public:
    string getPermutation(int n, int k) {
        string digits = "123456789", result;
        int block = 1;
        for (int i = 1; i < n; ++i) block *= i;
        --k;
        while (n) {
            int index = k / block;
            result += digits[index];
            digits.erase(index, 1);
            k %= block;
            if (--n) block /= n;
        }
        return result;
    }
};
