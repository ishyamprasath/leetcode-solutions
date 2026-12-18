class Solution {
public:
    int divide(int dividend, int divisor) {
        long long remaining = abs((long long)dividend);
        long long unit = abs((long long)divisor), quotient = 0;
        for (int bit = 31; bit >= 0; --bit) {
            long long chunk = unit << bit;
            if (chunk <= remaining) {
                remaining -= chunk;
                quotient += 1LL << bit;
            }
        }
        if ((dividend < 0) != (divisor < 0)) quotient = -quotient;
        return min(quotient, (long long)INT_MAX);
    }
};
