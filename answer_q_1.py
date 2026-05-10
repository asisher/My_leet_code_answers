class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        for idx in range(len(nums)-1):
            start = idx
            for start in range(start + 1,len(nums)):
                if nums[idx] + nums[start] == target:
                    return [idx, start]
        return []
        