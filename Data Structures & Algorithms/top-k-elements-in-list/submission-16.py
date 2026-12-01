class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        

        #looop through O(m) O(m)
        #dictionar of coutns 
        count = defaultdict(int)
        for n in nums:
            count[n] += 1

        # O(n) log k
        #min heap

        # return the heap

        heap = []
        for key, val in count.items():

            tup = (val, key)
            heapq.heappush(heap, tup)

            if len(heap) > k:
                heapq.heappop(heap)

        res = []

        res = [key for val, key in heap]
        return res







