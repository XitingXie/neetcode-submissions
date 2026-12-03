from collections import deque
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        decreasing = [(temperatures[0],0)]
        res = [0] * len(temperatures)
        i = 1
        while i < len(temperatures):
            t = temperatures[i]

            while decreasing:
                if t > decreasing[-1][0]:
                    d = decreasing.pop()
                    res[d[1]] = i-d[1]
                else:
                    break
            decreasing.append((t,i))
            i+=1
        return res



        