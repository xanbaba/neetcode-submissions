class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [0]
        res = [0] * len(temperatures)
        for i in range(1, len(temperatures)):
            t = temperatures[i]
            print(stack[-1])
            while stack and temperatures[stack[-1]] < t: 
                j = stack.pop()
                print(f"j: {j}")
                res[j] = i - j
            stack.append(i)
        return res
            
            

