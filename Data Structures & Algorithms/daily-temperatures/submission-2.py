class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []  # [temp,idx]
        result = [0]*len(temperatures)

        for i, x in enumerate(temperatures):
            while stack and x > stack[-1][0]:
                t, j = stack.pop()
                result[j] = i - j
            stack.append([x,i])

        return result




        