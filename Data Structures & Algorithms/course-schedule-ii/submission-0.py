class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegree= {}
        graph = []
        
        for i in range(numCourses):
            indegree[i] = 0
            graph.append([])

        for a , b  in prerequisites:
                indegree[a] += 1
                graph[b].append(a)
        
        queue = deque([i for i in range(numCourses) if indegree[i] == 0])
        result = []

        while queue:
            node = queue.popleft()
            result.append(node)
            for neighbor in graph[node]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:          # 空 1：幾時入 queue？
                    queue.append(neighbor)

        return result if len(result) == numCourses else []   # 空 2：點知冇 cycle？
                    