class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        freq = {}
        for v in s:
            freq[v] = freq.get(v , 0) + 1
        for w in t:
            if freq.get(w ,0) == 0:
                return False
            freq[w] -= 1
        return True