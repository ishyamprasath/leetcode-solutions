class Solution {
    public int longestIncreasingPath(int[][] matrix) {
        int rows = matrix.length, cols = matrix[0].length;
        int[][] degree = new int[rows][cols];
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        java.util.ArrayDeque<Integer> queue = new java.util.ArrayDeque<>();
        for (int r = 0; r < rows; ++r) for (int c = 0; c < cols; ++c) {
            for (int k = 0; k < 4; ++k) {
                int a = r + dr[k], b = c + dc[k];
                if (a >= 0 && a < rows && b >= 0 && b < cols && matrix[a][b] > matrix[r][c]) ++degree[r][c];
            }
            if (degree[r][c] == 0) queue.add(r * cols + c);
        }
        int length = 0;
        while (!queue.isEmpty()) {
            ++length;
            for (int count = queue.size(); count > 0; --count) {
                int cell = queue.remove(), r = cell / cols, c = cell % cols;
                for (int k = 0; k < 4; ++k) {
                    int a = r + dr[k], b = c + dc[k];
                    if (a >= 0 && a < rows && b >= 0 && b < cols && matrix[a][b] < matrix[r][c] && --degree[a][b] == 0) queue.add(a * cols + b);
                }
            }
        }
        return length;
    }
}
