class Solution {
public:
    vector<vector<string>> solveNQueens(int n) {
        vector<vector<string>> result;
        vector<string> board(n, string(n, '.'));
        vector<bool> col(n), sum(2 * n), diff(2 * n);
        auto place = [&](auto&& self, int r) -> void {
            if (r == n) {
                result.push_back(board);
                return;
            }
            for (int c = 0; c < n; ++c) {
                int a = r + c, b = r - c + n;
                if (col[c] || sum[a] || diff[b]) continue;
                col[c] = sum[a] = diff[b] = true;
                board[r][c] = 'Q';
                self(self, r + 1);
                board[r][c] = '.';
                col[c] = sum[a] = diff[b] = false;
            }
        };
        place(place, 0);
        return result;
    }
};
