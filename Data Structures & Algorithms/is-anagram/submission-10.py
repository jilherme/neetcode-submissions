class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        charCounts = {}
        if len(s) != len(t):
            return False
        
        # approach 1: sort both and compare
        # approch 2: create a dict with char occurrences for S and iterate T.

        for char in s:
            if char in charCounts:
                charCounts[char] +=1
            else:
                charCounts[char] =1

        for char_t in t:

            if char_t not in charCounts:
                return False

            if charCounts.get(char_t)>0:
                charCounts[char_t] -=1
            else:
                return False

        return True
