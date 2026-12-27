class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = {i: [] for i in range(numCourses)} # course: dependences
        for a,b in prerequisites:
            preMap[a].append(b)
        
        # visitSet = all courses along the curr DFS path
        visitSet = set()
        def dfs(crs):
            # base case
            if crs in visitSet: # loop
                return False
            if not preMap[crs]: # no prerequisite
                return True

            visitSet.add(crs)
            for pre in preMap[crs]:
                if not dfs(pre):  return False
            visitSet.remove(crs)
            preMap[crs] = []  # check the prerequisite
            return True
        
        for crs in range(numCourses):  # if not fully connected graph
            if not dfs(crs): return False

        return True