class Solution {
    public boolean validUtf8(int[] data) {
        int remaining = 0;
        for (int value : data) {
            if (remaining > 0) {
                if ((value & 192) != 128) return false;
                --remaining;
            } else if ((value & 128) == 0) continue;
            else if ((value & 224) == 192) remaining = 1;
            else if ((value & 240) == 224) remaining = 2;
            else if ((value & 248) == 240) remaining = 3;
            else return false;
        }
        return remaining == 0;
    }
}
