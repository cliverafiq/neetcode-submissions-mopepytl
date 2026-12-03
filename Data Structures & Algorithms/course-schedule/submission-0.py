from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        graph = []
        for _ in range(numCourses):
            graph.append([])
        
        required = [0] * numCourses

        for course, pre in prerequisites:
            graph[pre].append(course)     
            required[course] += 1

        unlocked = deque()

        for i, needed in enumerate(required):
            if needed == 0:
                unlocked.append(i)
        
        while unlocked:
            pre = unlocked.popleft()
            for course in graph[pre]:
                required[course] -= 1
                if required[course] == 0:
                    unlocked.append(course)
        
        for needed in required:
            if needed != 0:
                return False
        
        return True


        


        
