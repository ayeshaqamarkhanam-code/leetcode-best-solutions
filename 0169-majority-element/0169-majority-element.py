class Solution(object):
    def majorityElement(self, nums):
        res = majority = 0
        for n in nums:
            if majority == 0:
                res = n
            majority += 1 if n == res else -1
        return res