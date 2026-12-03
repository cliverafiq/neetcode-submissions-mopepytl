from collections import deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        graph = []
        for i in range(numCourses):
            graph.append([])
        
        required = [0] * numCourses

        for course, pre in prerequisites:
            graph[pre].append(course)
            required[course] += 1

        unlocked = deque()

        for i, course in enumerate(required):
            if course == 0:
                unlocked.append(i)

        order = []

        while unlocked:
            pre = unlocked.popleft()
            order.append(pre)
            for course in graph[pre]:
                required[course] -= 1
                if required[course] == 0:
                    unlocked.append(course)
        
        for c in required:
            if c != 0:
                return []
        return order