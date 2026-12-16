class Solution {
public:
    int numDecodings(string s) {
        unsigned next = 1, after = 0;
        for (int i = (int)s.size() - 1; i >= 0; --i) {
            unsigned ways = s[i] == '0' ? 0 : next;
            if (i + 1 < s.size() && (s[i] == '1' || (s[i] == '2' && s[i + 1] <= '6')))
                ways += after;
            after = next;
            next = ways;
        }
        return next;
    }
};
