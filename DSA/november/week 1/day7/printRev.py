def printReverse(arr, i):

    if i == len(arr):
        return

    printReverse(arr, i + 1)

    print(arr[i])


arr = [10, 20, 30, 40, 50]
printReverse(arr, 0)