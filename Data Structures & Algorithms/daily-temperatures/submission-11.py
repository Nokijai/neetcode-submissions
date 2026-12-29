class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        waiting_time = []
        ans = [0] * len(temperatures)
        for i , temp in enumerate(temperatures):
            if not waiting_time:
                waiting_time.append(i)
                continue
            
            while waiting_time and temp > temperatures[waiting_time[-1]]:
                ans[waiting_time[-1]] = i - waiting_time[-1]
                waiting_time.pop()
            waiting_time.append(i)
        return ans