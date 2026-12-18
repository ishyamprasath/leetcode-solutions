class Solution {
public:
    int countDigitOne(int n) {
        long long total = 0;
        for (long long place = 1; place <= n; place *= 10) {
            long long cycle = place * 10;
            total += n / cycle * place;
            total += clamp(n % cycle - place + 1, 0LL, place);
        }
        return total;
    }
};
