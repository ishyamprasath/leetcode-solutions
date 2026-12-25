class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        def digits(node):
            values = []
            while node:
                values.append(node.val)
                node = node.next
            return values

        left, right = digits(l1), digits(l2)
        carry = 0
        result = None
        while left or right or carry:
            total = carry + (left.pop() if left else 0) + (right.pop() if right else 0)
            carry, digit = divmod(total, 10)
            result = ListNode(digit, result)
        return result
