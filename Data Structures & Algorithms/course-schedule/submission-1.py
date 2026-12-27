class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = {i: [] for i in range(numCourses)} # course: dependences
        for a,b in prerequisites:
            preMap[a].append(b)

        path = set()
        def dfs(c):
            if c in path:
                return False
            if not preMap[c]:
                return True
            path.add(c)
            for p in preMap[c]:
                if not dfs(p):
                    return False
            path.remove(c)
            preMap[c] = []
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return False

        return True