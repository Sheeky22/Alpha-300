class Solution:
    def findNthFromEnd(self, head, n):

        slow = head
        fast = head

        for _ in range(n):
            if fast is None:
                return None
            fast = fast.next

        while fast:
            slow = slow.next
            fast = fast.next

        return slow