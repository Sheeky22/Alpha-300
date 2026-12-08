class Solution:
    def reverseBetween(self, head, left, right):

        dummy = ListNode(0)
        dummy.next = head

        prev = dummy

        for _ in range(left - 1):
            prev = prev.next

        current = prev.next

        for _ in range(right - left):
            move = current.next

            current.next = move.next
            move.next = prev.next
            prev.next = move

        return dummy.next