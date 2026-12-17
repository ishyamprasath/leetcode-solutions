class Solution {
public:
    int countPrimes(int n) {
        if (n < 3) return 0;
        vector<bool> prime(n, true);
        for (int i = 2; i * i < n; ++i)
            if (prime[i])
                for (int j = i * i; j < n; j += i) prime[j] = false;
        return count(prime.begin() + 2, prime.end(), true);
    }
};
