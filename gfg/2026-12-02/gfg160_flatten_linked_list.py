class Solution:
    def flatten(self, head):
        vals = []
        h = head
        while h:
            b = h
            while b:
                vals.append(b.data)
                b = b.bottom
            h = h.next
        vals.sort()
        dummy = Node(0)
        cur = dummy
        for v in vals:
            cur.bottom = Node(v)
            cur = cur.bottom
        return dummy.bottom
