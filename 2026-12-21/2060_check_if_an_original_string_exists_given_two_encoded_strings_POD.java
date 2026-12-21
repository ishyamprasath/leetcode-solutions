class Solution {
    private String first, second;
    private byte[][][] memo;

    public boolean possiblyEquals(String s1, String s2) {
        first = s1;
        second = s2;
        memo = new byte[s1.length() + 1][s2.length() + 1][1999];
        return match(0, 0, 0);
    }

    private boolean digit(char c) {
        return c >= '0' && c <= '9';
    }

    private boolean match(int i, int j, int extra) {
        if (i == first.length() && j == second.length()) return extra == 0;
        int key = extra + 999;
        if (memo[i][j][key] != 0) return memo[i][j][key] == 1;
        memo[i][j][key] = (byte) (advance(i, j, extra) ? 1 : 2);
        return memo[i][j][key] == 1;
    }

    private boolean advance(int i, int j, int extra) {
        if (extra <= 0) {
            int length = 0;
            for (int k = i; k < first.length() && digit(first.charAt(k)); ++k) {
                length = length * 10 + first.charAt(k) - '0';
                if (match(k + 1, j, extra + length)) return true;
            }
        }
        if (extra >= 0) {
            int length = 0;
            for (int k = j; k < second.length() && digit(second.charAt(k)); ++k) {
                length = length * 10 + second.charAt(k) - '0';
                if (match(i, k + 1, extra - length)) return true;
            }
        }
        boolean left = i < first.length() && !digit(first.charAt(i));
        boolean right = j < second.length() && !digit(second.charAt(j));
        if (extra < 0) return left && match(i + 1, j, extra + 1);
        if (extra > 0) return right && match(i, j + 1, extra - 1);
        return left && right && first.charAt(i) == second.charAt(j) && match(i + 1, j + 1, 0);
    }
}
