class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = []
        indegree = {}
        for i in range(numCourses):
            indegree[i] = 0
            graph.append([])


        for a , b in prerequisites:
            indegree[a] += 1
            graph[b].append(a)
        
        queue = deque([i for i in range(numCourses) if indegree[i] == 0])
        ans = []
        while queue:
            ready = queue[0]
            ans.append(ready)
            for child in graph[ready]:
                indegree[child] -= 1
                if indegree[child] == 0:
                    queue.append(child)
            queue.popleft()
        return ans if len(ans) == numCourses else []