class Solution {
    public int minDeletion(String s, int k) {
        int[] counts = new int[26];
        for (char letter : s.toCharArray()) {
            ++counts[letter - 'a'];
        }
        java.util.Arrays.sort(counts);
        int deletions = 0;
        for (int i = 0; i < counts.length - k; ++i) {
            deletions += counts[i];
        }
        return deletions;
    }
}
