class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {i: set() for i in range(numCourses)}
        indegree = [0] * numCourses

        for edge in prerequisites:
            adj[edge[1]].add(edge[0])
            indegree[edge[0]] += 1

        q = [i for i in range(numCourses) if indegree[i] == 0]

        visited = 0

        while q:
            ele = q.pop(0)
            visited += 1
            for i in adj[ele]:
                indegree[i] -=1
                if indegree[i] == 0:
                    q.append(i)
        
        return visited == numCourses


        