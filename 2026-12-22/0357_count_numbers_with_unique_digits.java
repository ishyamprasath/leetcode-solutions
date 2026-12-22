class Solution {
    public int countNumbersWithUniqueDigits(int n) {
        if (n == 0) return 1;
        int total = 10, ways = 9;
        for (int length = 2; length <= Math.min(n, 10); ++length) {
            ways *= 11 - length;
            total += ways;
        }
        return total;
    }
}
