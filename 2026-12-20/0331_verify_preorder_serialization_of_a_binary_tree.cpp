class Solution {
public:
    bool isValidSerialization(string preorder) {
        int slots = 1;
        for (int i = 0; i < preorder.size();) {
            if (!slots) return false;
            --slots;
            if (preorder[i] != '#') slots += 2;
            while (i < preorder.size() && preorder[i] != ',') ++i;
            ++i;
        }
        return slots == 0;
    }
};
