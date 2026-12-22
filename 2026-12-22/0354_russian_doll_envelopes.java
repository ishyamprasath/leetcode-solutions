class Solution {
    public int maxEnvelopes(int[][] envelopes) {
        java.util.Arrays.sort(envelopes, (a, b) -> a[0] == b[0] ? Integer.compare(b[1], a[1]) : Integer.compare(a[0], b[0]));
        int[] tails = new int[envelopes.length];
        int size = 0;
        for (int[] envelope : envelopes) {
            int index = java.util.Arrays.binarySearch(tails, 0, size, envelope[1]);
            if (index < 0) index = -index - 1;
            tails[index] = envelope[1];
            if (index == size) ++size;
        }
        return size;
    }
}
