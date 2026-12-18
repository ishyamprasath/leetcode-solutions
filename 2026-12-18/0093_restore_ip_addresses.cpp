class Solution {
public:
    vector<string> restoreIpAddresses(string s) {
        vector<string> result;
        auto search = [&](auto&& self, int pos, int parts, string address) -> void {
            if (!parts) {
                if (pos == s.size()) result.push_back(address);
                return;
            }
            int value = 0;
            for (int i = pos; i < s.size() && i < pos + 3; ++i) {
                if (i > pos && s[pos] == '0') break;
                value = value * 10 + s[i] - '0';
                if (value > 255) break;
                self(self, i + 1, parts - 1, address + (pos ? "." : "") + s.substr(pos, i - pos + 1));
            }
        };
        search(search, 0, 4, "");
        return result;
    }
};
