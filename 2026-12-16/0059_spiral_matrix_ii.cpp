class Solution {
public:
    vector<vector<int>> generateMatrix(int n) {
        vector<vector<int>> grid(n, vector<int>(n));
        int r = 0, c = 0, dr = 0, dc = 1;
        for (int k = 1; k <= n * n; ++k) {
            grid[r][c] = k;
            int x = r + dr, y = c + dc;
            if (x < 0 || x >= n || y < 0 || y >= n || grid[x][y]) {
                swap(dr, dc);
                dc = -dc;
            }
            r += dr;
            c += dc;
        }
        return grid;
    }
};
