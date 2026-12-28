class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool
        """
        i = 0 
        n = len(nums)
        window = set()

        for j in range(0,n):
            if abs(i-j) > k :
                window.remove(nums[i])
                i = i + 1
            
            if nums[j] in window:
                return True

            window.add(nums[j])
            
        return False
    