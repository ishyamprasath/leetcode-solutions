class Solution {
    public java.util.List<Integer> lexicalOrder(int n) {
        java.util.List<Integer> result = new java.util.ArrayList<>();
        int value = 1;
        for (int i = 0; i < n; ++i) {
            result.add(value);
            if (value <= n / 10) value *= 10;
            else {
                while (value % 10 == 9 || value >= n) value /= 10;
                ++value;
            }
        }
        return result;
    }
}
