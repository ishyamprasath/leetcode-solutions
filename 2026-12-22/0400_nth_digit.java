class Solution {
    public int findNthDigit(int n) {
        long index = n, start = 1;
        int digits = 1;
        while (index > 9 * start * digits) {
            index -= 9 * start * digits;
            start *= 10;
            ++digits;
        }
        String number = Long.toString(start + (index - 1) / digits);
        return number.charAt((int) ((index - 1) % digits)) - '0';
    }
}
