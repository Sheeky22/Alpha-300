class Stack:

    def __init__(self):
        self.top = None

    def push(self, val):
        newNode = Node(val)
        newNode.next = self.top
        self.top = newNode

    def pop(self):
        if self.top is None:
            return -1

        val = self.top.val
        self.top = self.top.next
        return val

    def peek(self):
        if self.top is None:
            return -1

        return self.top.val

    def isEmpty(self):
        return self.top is None