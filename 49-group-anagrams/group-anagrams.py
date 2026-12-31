#HashMap and Character frequency counting
from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # defaultdict(list) - automatically creates an empty list whenever a new key is accessed.
        groups = defaultdict(list)
        for word in strs:
            count = [0] * 26
            for char in word:
                count[ord(char) - ord('a')] += 1
            # Convert the frequency list into a tuple because dictionary keys must be hashable. Lists cannot be dictionary keys, but tuples containing integers can.
            groups[tuple(count)].append(word)
        return list(groups.values())
        