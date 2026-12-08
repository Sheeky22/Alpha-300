class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


class MyLinkedList:

    def __init__(self):
        self.head = None

    def get(self, index: int) -> int:
        current = self.head

        for _ in range(index):
            if current is None:
                return -1
            current = current.next

        if current is None:
            return -1

        return current.val

    def addAtHead(self, val: int) -> None:
        newNode = Node(val)
        newNode.next = self.head
        self.head = newNode

    def addAtTail(self, val: int) -> None:
        newNode = Node(val)

        if self.head is None:
            self.head = newNode
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = newNode

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0:
            return

        if index == 0:
            self.addAtHead(val)
            return

        current = self.head

        for _ in range(index - 1):
            if current is None:
                return
            current = current.next

        if current is None:
            return

        newNode = Node(val)
        newNode.next = current.next
        current.next = newNode

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or self.head is None:
            return

        if index == 0:
            self.head = self.head.next
            return

        current = self.head

        for _ in range(index - 1):
            if current.next is None:
                return
            current = current.next

        if current.next is None:
            return

        current.next = current.next.next