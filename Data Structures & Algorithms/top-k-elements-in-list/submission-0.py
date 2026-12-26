class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashh ={}
        for ch in nums:
            hashh[ch] = 1+hashh.get(ch,0)
        
        res = [ ]
        n=k
        x = dict(sorted(hashh.items(),key=lambda item:item[1]))
        while n:
            

            key,value = x.popitem()
            res.append(key)
            n-=1

        return res