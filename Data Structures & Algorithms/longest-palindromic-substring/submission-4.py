class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        res_l = -1
        res = 0

        for i in range(len(s)):

            cur_len = -1
            l, r = i, i

            while l >= 0 and r < len(s) and s[l] == s[r]:
                cur_len += 2
                l-=1
                r+=1
            if cur_len > res:
                res = max(cur_len, res)
                res_l = l+1


        for i in range(len(s)-1):

            cur_len = 0
            l, r = i, i+1

            while l >= 0 and r < len(s) and s[l] == s[r]:
                cur_len += 2
                l-=1
                r+=1

            if cur_len > res:
                res = max(cur_len, res)
                res_l = l+1



        return s[res_l:res_l + res]
