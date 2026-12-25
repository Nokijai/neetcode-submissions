class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(not(len(s) == len(t))):
            return False
        count = {}

        for char in s:
            if char not in count:
                count[char] = 1
                continue
            count[char] += 1
        
        for char in t:
            if(char not in count):
                return False
            if(count[char] <= 0): 
                return False
            count[char] -= 1
        return True
