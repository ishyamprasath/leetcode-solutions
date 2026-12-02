class Solution:
    def isPalindrome(self, head):
        vals = []
        cur = head
        while cur:
            vals.append(cur.data)
            cur = cur.next
        return vals == vals[::-1]
