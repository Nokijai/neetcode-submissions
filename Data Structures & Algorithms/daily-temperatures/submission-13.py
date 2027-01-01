class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        ans = [0] * len(temperatures)
        left = 0
        for right , temp in enumerate(temperatures):
            while stack and temp > temperatures[stack[-1]]:
                ans[stack[-1]] = right - stack[-1]
                stack.pop()
                
            stack.append(right)
        return ans