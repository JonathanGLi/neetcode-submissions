class TimeMap:

    def __init__(self):
        self.mapp = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.mapp[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:

        N = len(self.mapp[key])

        l, r = 0, N-1

        res = ""

        while l <= r:

            m = (l + r)//2

            if self.mapp[key][m][0] <= timestamp:
                res = self.mapp[key][m][1]
                l = m + 1

            elif self.mapp[key][m][0] > timestamp:
                r = m - 1

        return res

        