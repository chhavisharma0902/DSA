class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        max_sum = float('-inf')
        curr_sum = 0
        n = len(nums)
        i = 0
        j = 0
        while j < k :
            curr_sum = curr_sum + nums[j]
            j = j + 1

        max_sum = max(max_sum , curr_sum)

        while j < n :
            curr_sum = curr_sum - nums[i]
            curr_sum = curr_sum + nums[j]
            i = i + 1
            j = j + 1
            max_sum = max(max_sum , curr_sum)

        return float(max_sum)/k
        