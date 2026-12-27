class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        exist = set()
        max_length = 0 
        left = 0
        count = 0
        for right , c in enumerate(s):
            while(c in exist):
                exist.remove(s[left])
                left+=1
            exist.add(c)
            max_length = max(max_length , right - left + 1)

        return max_length

