class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        freq = {}
        for c in s1:
            freq[c] = freq.get(c ,0) + 1
        left = 0
        need = {}

        for right , c in enumerate(s2):
            
            need[c] = need.get(c , 0) + 1
            while(right - left + 1 > len(s1)):
                need[s2[left]] -= 1

                if need[s2[left]] == 0:
                    del need[s2[left]]
                left += 1
            if freq == need and right - left + 1 == len(s1):
                return True

        return False