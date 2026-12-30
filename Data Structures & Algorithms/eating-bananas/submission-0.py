class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        m = piles[0]
        for i in range(1,len(piles)):
            m = max(m,piles[i])
        
        res = m
        l,r = 1,m

        while(l<=r):
            k = l +(r-l)//2
            total = 0
            for p in piles:
                total += math.ceil(float(p)/k)
            if total > h:
                l=k+1
            else:
                res = k
                r=k-1
                
        return res
                