class Solution:
    def reverseKGroup(self, head, k):

        current = head
        count = 0

        # Check whether k nodes exist
        while current and count < k:
            current = current.next
            count += 1

        if count < k:
            return head

        # Reverse the current group
        prev = None
        current = head

        for _ in range(k):
            nextNode = current.next
            current.next = prev
            prev = current
            current = nextNode

        # Connect to the next reversed group
        head.next = self.reverseKGroup(current, k)

        return prev