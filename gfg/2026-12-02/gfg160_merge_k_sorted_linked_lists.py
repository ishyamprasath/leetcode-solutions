import heapq
class Solution:
    def mergeKLists(self, arr):
        heap = []
        for i, node in enumerate(arr):
            if node:
                heapq.heappush(heap, (node.data, i, node))
        if not heap:
            return None
        first = heap[0][2]
        Node = type(first)
        dummy = Node(0)
        cur = dummy
        while heap:
            val, i, node = heapq.heappop(heap)
            cur.next = node
            cur = cur.next
            if node.next:
                heapq.heappush(heap, (node.next.data, i, node.next))
        return dummy.next
