class Solution:
    def numDecodings(self, s: str) -> int:
        


        # make 
        # dyanamic programing 

        memo = {}
        N = len(s)

        # returns numer of ways to decode s[i:]
        def dfs(i):

            if i in memo:
                return memo[i]

            # base case
            if i == N:
                return 1

            res = 0

            # recursive case
            # recursive case
            # takes dum of the outputs of retsive calls and returns it
            if int(s[i]) < 1 or int(s[i]) > 9:
                return 0

            res += dfs(i+1)

            if (int(s[i]) == 1 and i+1 < len(s)) or (int(s[i]) == 2 and i+1 < len(s) and int(s[i+1]) <= 6):
                res += dfs(i+2)

            memo[i] = res
            return memo[i]

        return dfs(0)
        