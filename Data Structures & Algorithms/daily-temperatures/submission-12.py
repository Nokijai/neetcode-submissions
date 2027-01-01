class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        ans = [0] * len(temperatures)
        left = 0
        for right , temp in enumerate(temperatures):
            if not stack:
                stack.append(right)
                continue
            if temp <= temperatures[stack[-1]]:
                stack.append(right)
                continue
            while stack and temp > temperatures[stack[-1]]:
                ans[stack[-1]] = right - stack[-1]
                stack.pop()
                
            stack.append(right)
        return ans