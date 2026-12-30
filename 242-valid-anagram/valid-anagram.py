class Solution:
    def isAnagram(self, s: str, t: str) -> bool:  # s: str - type hinting
        if len(s) != len(t):
            return False
        count = [0] * 26  # It creates a list of 26 elements initialized to zero, representing the 26 English alphabets.
        for i in range(len(s)):
            # The ord() function returns the Unicode numerical value of a character. ord('a') = 97, ord('b') = 98 conversion into indexes
            count[ord(s[i]) - ord("a")] += 1
            count[ord(t[i]) - ord("a")] -= 1

        return all(c == 0 for c in count)
