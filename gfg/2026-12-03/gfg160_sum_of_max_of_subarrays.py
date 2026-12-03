# GFG 160: https://www.geeksforgeeks.org/problems/sum-of-max-of-subarrays/1
class Solution:
    def sumOfMax(self, arr):
        n = len(arr)
        left = [0] * n
        right = [0] * n
        st = []
        for i in range(n):
            while st and arr[st[-1]] <= arr[i]:
                st.pop()
            left[i] = i - (st[-1] if st else -1)
            st.append(i)
        st = []
        for i in range(n - 1, -1, -1):
            while st and arr[st[-1]] < arr[i]:
                st.pop()
            right[i] = (st[-1] if st else n) - i
            st.append(i)
        return sum(arr[i] * left[i] * right[i] for i in range(n))
