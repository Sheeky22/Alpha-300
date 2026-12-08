class Solution:
    def reverseWords(self, s: str) -> str:

        words = s.split()

        def reverse(i, j):
            if i >= j:
                return

            words[i], words[j] = words[j], words[i]

            reverse(i + 1, j - 1)

        reverse(0, len(words) - 1)

        return " ".join(words)