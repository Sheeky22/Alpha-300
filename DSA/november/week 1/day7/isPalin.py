class Solution:
    def isPalindrome(self, s: str) -> bool:

        def check(i, j):

            if i >= j:
                return True

            if s[i] != s[j]:
                return False

            return check(i + 1, j - 1)

        return check(0, len(s) - 1)