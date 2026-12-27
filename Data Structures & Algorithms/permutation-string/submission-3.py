class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        left = 0
        freq = {}
        for c1 in s1:
            freq[c1] = freq.get(c1 , 0) + 1

        window = {}
        for right , c in enumerate(s2):
            window[c] = window.get(c , 0) + 1
            while(right - left + 1 > len(s1)):
                window[s2[left]] -= 1
                if window[s2[left]] == 0:
                    del window[s2[left]]
                left += 1
            if right - left + 1 == len(s1) and window == freq:
                return True
        return False