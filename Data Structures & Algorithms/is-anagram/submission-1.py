class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return soerted(s) == sorted(t)