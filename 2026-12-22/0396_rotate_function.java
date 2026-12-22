class Solution {
    public int maxRotateFunction(int[] nums) {
        long sum = 0, value = 0;
        for (int i = 0; i < nums.length; ++i) {
            sum += nums[i];
            value += (long) i * nums[i];
        }
        long best = value;
        for (int i = nums.length - 1; i > 0; --i) {
            value += sum - (long) nums.length * nums[i];
            best = Math.max(best, value);
        }
        return (int) best;
    }
}
