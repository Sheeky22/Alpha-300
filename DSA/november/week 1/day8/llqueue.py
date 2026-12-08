class Queue:

    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, val):
        newNode = Node(val)

        if self.rear is None:
            self.front = newNode
            self.rear = newNode
            return

        self.rear.next = newNode
        self.rear = newNode

    def dequeue(self):
        if self.front is None:
            return -1

        val = self.front.val
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        return val

    def peek(self):
        if self.front is None:
            return -1

        return self.front.val

    def isEmpty(self):
        return self.front is None