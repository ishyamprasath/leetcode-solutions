class Solution {
public:
    void solveSudoku(vector<vector<char>>& board) {
        int rows[9]{}, cols[9]{}, boxes[9]{};
        vector<pair<int, int>> empty;
        for (int r = 0; r < 9; ++r) for (int c = 0; c < 9; ++c) {
            if (board[r][c] == '.') {
                empty.emplace_back(r, c);
                continue;
            }
            int bit = 1 << (board[r][c] - '1');
            rows[r] |= bit;
            cols[c] |= bit;
            boxes[r / 3 * 3 + c / 3] |= bit;
        }
        auto search = [&](auto&& self, int index) -> bool {
            if (index == empty.size()) return true;
            auto [r, c] = empty[index];
            int box = r / 3 * 3 + c / 3;
            int available = 511 & ~(rows[r] | cols[c] | boxes[box]);
            while (available) {
                int bit = available & -available;
                available ^= bit;
                rows[r] |= bit;
                cols[c] |= bit;
                boxes[box] |= bit;
                board[r][c] = '1' + __builtin_ctz(bit);
                if (self(self, index + 1)) return true;
                rows[r] ^= bit;
                cols[c] ^= bit;
                boxes[box] ^= bit;
            }
            board[r][c] = '.';
            return false;
        };
        search(search, 0);
    }
};
