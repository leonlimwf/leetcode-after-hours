class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        count = Counter(s)
        for char in t:
            if count[char] == 0:
                return char
            count[char] -= 1
