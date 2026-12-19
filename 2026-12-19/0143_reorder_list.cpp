class Solution {
public:
    void reorderList(ListNode* head) {
        auto slow = head, fast = head;
        while (fast->next && fast->next->next) {
            slow = slow->next;
            fast = fast->next->next;
        }
        auto tail = slow->next;
        slow->next = nullptr;
        ListNode* reverse = nullptr;
        while (tail) {
            auto next = tail->next;
            tail->next = reverse;
            reverse = tail;
            tail = next;
        }
        while (reverse) {
            auto left = head->next, right = reverse->next;
            head->next = reverse;
            reverse->next = left;
            head = left;
            reverse = right;
        }
    }
};
