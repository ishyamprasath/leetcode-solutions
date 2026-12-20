class Solution {
public:
    vector<int> findMinHeightTrees(int n, vector<vector<int>>& edges) {
        if (n == 1) return {0};
        vector<vector<int>> graph(n);
        vector<int> degree(n);
        for (auto& edge : edges) {
            int a = edge[0], b = edge[1];
            graph[a].push_back(b);
            graph[b].push_back(a);
            ++degree[a];
            ++degree[b];
        }
        vector<int> leaves;
        for (int i = 0; i < n; ++i) if (degree[i] == 1) leaves.push_back(i);
        while (n > 2) {
            n -= leaves.size();
            vector<int> next;
            for (int leaf : leaves)
                for (int neighbor : graph[leaf])
                    if (--degree[neighbor] == 1) next.push_back(neighbor);
            leaves.swap(next);
        }
        return leaves;
    }
};
