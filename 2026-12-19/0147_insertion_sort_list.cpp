class Solution {
public:
    ListNode* insertionSortList(ListNode* head) {
        ListNode sorted;
        while (head) {
            auto node = head;
            head = head->next;
            auto prev = &sorted;
            while (prev->next && prev->next->val <= node->val) prev = prev->next;
            node->next = prev->next;
            prev->next = node;
        }
        return sorted.next;
    }
};
