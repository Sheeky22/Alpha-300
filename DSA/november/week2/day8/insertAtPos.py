def insertAtPosition(head, position, val):

    newNode = Node(val)

    if position == 0:
        newNode.next = head
        return newNode

    current = head

    for _ in range(position - 1):
        if current is None:
            return head
        current = current.next

    if current is None:
        return head

    newNode.next = current.next
    current.next = newNode

    return head