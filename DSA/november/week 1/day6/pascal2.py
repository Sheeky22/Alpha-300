class Solution:
    def getRow(self, rowIndex: int) -> list[int]:

        row = [1]

        for i in range(rowIndex):

            newRow = [1] * (len(row) + 1)

            for j in range(1, len(row)):
                newRow[j] = row[j-1] + row[j]

            row = newRow

        return row