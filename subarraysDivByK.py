class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:

        d = {0: 1} 
        ps= 0
        c = 0

        for i in nums:
            ps += i
            q = ps % k
            if q < 0:
                q += k
            if q in d:
                c += d[q]
            if q in d:
                d[q] += 1
            else:
                d[q] = 1

        return c
