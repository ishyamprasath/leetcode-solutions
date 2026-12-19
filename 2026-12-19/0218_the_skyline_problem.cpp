class Solution {
public:
    vector<vector<int>> getSkyline(vector<vector<int>>& buildings) {
        vector<pair<int, int>> events;
        for (const auto& b : buildings) {
            events.emplace_back(b[0], -b[2]);
            events.emplace_back(b[1], b[2]);
        }
        sort(events.begin(), events.end());
        multiset<int> heights{0};
        vector<vector<int>> result;
        size_t i = 0;
        while (i < events.size()) {
            int x = events[i].first;
            while (i < events.size() && events[i].first == x) {
                int height = events[i++].second;
                if (height < 0) heights.insert(-height);
                else heights.erase(heights.find(height));
            }
            int height = *heights.rbegin();
            if (result.empty() || result.back()[1] != height) result.push_back({x, height});
        }
        return result;
    }
};
