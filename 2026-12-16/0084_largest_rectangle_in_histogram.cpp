class Solution {
public:
    int largestRectangleArea(vector<int>& heights) {
        vector<int> stack;
        int best = 0, n = heights.size();
        for (int i = 0; i <= n; ++i) {
            while (!stack.empty() && (i == n || heights[stack.back()] > heights[i])) {
                int h = heights[stack.back()];
                stack.pop_back();
                int left = stack.empty() ? 0 : stack.back() + 1;
                best = max(best, h * (i - left));
            }
            stack.push_back(i);
        }
        return best;
    }
};
