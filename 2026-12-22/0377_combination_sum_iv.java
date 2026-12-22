class Solution {
    public int combinationSum4(int[] nums, int target) {
        int[] ways = new int[target + 1];
        ways[0] = 1;
        for (int sum = 1; sum <= target; ++sum) {
            for (int number : nums) {
                if (number <= sum) ways[sum] += ways[sum - number];
            }
        }
        return ways[target];
    }
}
