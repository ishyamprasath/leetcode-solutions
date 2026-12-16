class Solution {
public:
    string toHex(int num) {
        unsigned int value = num;
        string hex;
        do {
            hex += "0123456789abcdef"[value & 15];
            value >>= 4;
        } while (value);
        reverse(hex.begin(), hex.end());
        return hex;
    }
};
