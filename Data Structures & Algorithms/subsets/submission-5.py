class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        

# Keep a list. 
# Append everything in the list with the current element added. 
# Then add the element by itself. 
# And then just loop through all the elements. 

# After each iteration, the size of the list doubles, so the list size is at most 2^n. 
# And we append. We loop n times, so that's 2 × 2^n, so 2^(n + 1). 
# So, 2^(n + 1) time and space. 


        res = [[]]


        for n in nums:

            new_res = []

            for l in res:
                new_l = l.copy()
                new_l.append(n)

                new_res.append(new_l)
                new_res.append(l)

            res = new_res

        return res