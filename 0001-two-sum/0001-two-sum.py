class Solution(object):
    def twoSum(self, nums, target):
        s={}
        for i in range(len(nums)):
            a=target-nums[i]
            if a in s:
                return [s[a],i]
            s[nums[i]]=i