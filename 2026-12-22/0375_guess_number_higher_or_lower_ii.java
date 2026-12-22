class Solution {
    public int getMoneyAmount(int n) {
        int[][] cost = new int[n + 2][n + 2];
        for (int lo = n; lo >= 1; --lo) {
            for (int hi = lo + 1; hi <= n; ++hi) {
                int best = Integer.MAX_VALUE;
                for (int guess = lo; guess <= hi; ++guess) {
                    best = Math.min(best, guess + Math.max(cost[lo][guess - 1], cost[guess + 1][hi]));
                }
                cost[lo][hi] = best;
            }
        }
        return cost[1][n];
    }
}
