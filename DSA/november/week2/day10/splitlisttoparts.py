class Solution:
    def splitListToParts(self, head, k):

        length = 0
        current = head

        while current:
            length += 1
            current = current.next

        size, extra = divmod(length, k)

        result = []
        current = head

        for i in range(k):

            partHead = current
            partSize = size + (1 if i < extra else 0)

            for _ in range(partSize - 1):
                current = current.next

            if current:
                nextPart = current.next
                current.next = None
                current = nextPart

            result.append(partHead)

        return result