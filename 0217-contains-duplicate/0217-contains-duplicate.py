class Solution(object):
    def containsDuplicate(self, nums):
        return len(nums)!=len(set(nums))
        ## set doesn't allow duplicates, after removing the duplocates length of the given array and the length of the set array won't be same, that will return true if it's not equal i.e. duplicates are present