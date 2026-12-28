class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool
        """
        i = 0 
        window = set()
        n = len(nums)
        j = 0
        while j < n:
            if abs(i-j) > k :
                window.remove(nums[i])
                i = i + 1
            
            if nums[j] in window:
                return True

            window.add(nums[j])
            j = j + 1

        return False
    