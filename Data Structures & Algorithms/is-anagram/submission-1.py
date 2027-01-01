class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        str1 = sorted(list(s))
        str2 = sorted(list(t))

        return str1 == str2

