class Solution(object):
    def maximumSubarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        max_num = 0
        curr_sum = 0
        i = 0
        j = 0
        n = len(nums)
        freq = {}
        while j < k :
            freq[nums[j]] = freq.get(nums[j],0) + 1 
            curr_sum = curr_sum + nums[j]
            j = j + 1
        if len(freq)==k:
            max_num = max(curr_sum , max_num)
        
        while j < n :
            freq[nums[i]] = freq.get(nums[i],0) - 1
            if freq[nums[i]] == 0:
                del freq[nums[i]] 
            curr_sum = curr_sum - nums[i]
            i = i + 1

            freq[nums[j]] = freq.get(nums[j],0) + 1
            curr_sum = curr_sum + nums[j]
            j = j + 1
            if len(freq)==k:
                max_num = max(curr_sum , max_num)

        return max_num
