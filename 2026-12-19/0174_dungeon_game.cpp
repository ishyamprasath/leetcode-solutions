class Solution {
public:
    int calculateMinimumHP(vector<vector<int>>& dungeon) {
        int rows = dungeon.size(), cols = dungeon[0].size();
        vector<int> need(cols + 1, INT_MAX);
        need[cols - 1] = 1;
        for (int r = rows - 1; r >= 0; --r)
            for (int c = cols - 1; c >= 0; --c)
                need[c] = max(1, min(need[c], need[c + 1]) - dungeon[r][c]);
        return need[0];
    }
};
