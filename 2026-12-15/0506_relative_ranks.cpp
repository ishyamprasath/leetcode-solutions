class Solution {
public:
    vector<string> findRelativeRanks(vector<int>& score) {
        vector<int> order(score.size());
        iota(order.begin(), order.end(), 0);
        sort(order.begin(), order.end(), [&](int a, int b) { return score[a] > score[b]; });
        const string medals[] = {"Gold Medal", "Silver Medal", "Bronze Medal"};
        vector<string> ranks(score.size());
        for (int i = 0; i < order.size(); ++i)
            ranks[order[i]] = i < 3 ? medals[i] : to_string(i + 1);
        return ranks;
    }
};
