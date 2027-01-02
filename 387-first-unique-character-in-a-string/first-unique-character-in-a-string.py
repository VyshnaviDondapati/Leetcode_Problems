class Solution:
    def firstUniqChar(self, s: str) -> int:
        count = {} #empty dict
        for ch in s:
            count[ch] = count.get(ch, 0)+1 #count each ch freq
        for i,ch in enumerate(s):
            if count[ch] == 1: #freq of ch 1
                return i # return index
        return -1

        