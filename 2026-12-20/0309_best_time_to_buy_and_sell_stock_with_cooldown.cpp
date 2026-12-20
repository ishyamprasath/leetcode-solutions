class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int hold = -prices.front(), sold = 0, rest = 0;
        for (int i = 1; i < prices.size(); ++i) {
            int nextHold = max(hold, rest - prices[i]);
            int nextSold = hold + prices[i];
            rest = max(rest, sold);
            hold = nextHold;
            sold = nextSold;
        }
        return max(rest, sold);
    }
};
