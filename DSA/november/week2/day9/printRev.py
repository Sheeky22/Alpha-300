def printReverse(head):

    if head is None:
        return

    printReverse(head.next)

    print(head.val)