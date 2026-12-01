class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:



        # The idea is we want to save. As we're looping through, we want to save the days before that aren't already filled in. Day 30, we can save it in a stack: (30, 0), and then we have (38, 1). We put it in the stack, and I guess it eats down so that it's monotonically increasing. The 38 is larger than the 30, so then it would get rid of the 30. Because we know we save the index in a tuple, like index 0, then we update index 0's day count by the current index minus the past index. We just do that. 
        N = len(temperatures)
        
        res = [0 for i in range(N)]
        stack = []

        for i in range(N):

            while stack and stack[-1][0] < temperatures[i]:
                temp, idx = stack.pop()

                res[idx] = i - idx

            stack.append((temperatures[i], i))

        return res








            

