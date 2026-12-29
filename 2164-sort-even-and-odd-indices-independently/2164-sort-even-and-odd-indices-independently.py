class Solution(object):
    def sortEvenOdd(self, nums):
        e=[]
        o=[]
        r=[]
        for i in range(len(nums)):
            if i%2==0:
                e.append(nums[i])
            else:
                o.append(nums[i])
        e.sort()
        o.sort(reverse=True)
        for i in range(len(o)):
            r.append(e[i])
            r.append(o[i])
        if len(e)>len(o):
            r.append(e[-1])
        return r