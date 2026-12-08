class Solution:
    def isHappy(self, n: int) -> bool:

        slow = n
        fast = n

        while True:

            slow = self.nextNumber(slow)

            fast = self.nextNumber(self.nextNumber(fast))

            if fast == 1:
                return True

            if slow == fast:
                return False

    def nextNumber(self, n):

        total = 0

        while n:
            digit = n % 10
            total += digit * digit
            n //= 10

        return total