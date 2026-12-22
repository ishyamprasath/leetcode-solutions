class Solution {
    public int kthSmallest(int[][] matrix, int k) {
        int n = matrix.length, lo = matrix[0][0], hi = matrix[n - 1][n - 1];
        while (lo < hi) {
            int mid = (int) (lo + ((long) hi - lo) / 2);
            int col = n - 1, count = 0;
            for (int[] row : matrix) {
                while (col >= 0 && row[col] > mid) --col;
                count += col + 1;
            }
            if (count >= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
