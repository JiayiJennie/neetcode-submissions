class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        seen = []  # idx
        result = [0]*len(temperatures)

        for i, x in enumerate(temperatures):
            while seen and x > temperatures[seen[-1]]:
                j = seen.pop()
                result[j] = i - j
            seen.append(i)

        return result




        