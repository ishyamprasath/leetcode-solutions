class Solution {
public:
    int numTrees(int n) {
        long long count = 1;
        for (int i = 1; i <= n; ++i)
            count = count * (4 * i - 2) / (i + 1);
        return count;
    }
};
