class Solution:

    def reverse(self, head):

        prev = None
        current = head

        while current:
            nextNode = current.next
            current.next = prev
            prev = current
            current = nextNode

        return prev

    def plusOne(self, head):

        head = self.reverse(head)

        current = head
        carry = 1
        prev = None

        while current and carry:

            total = current.val + carry

            current.val = total % 10
            carry = total // 10

            prev = current
            current = current.next

        if carry:
            prev.next = ListNode(carry)

        return self.reverse(head)