class Solution(object):
    def smallestRangeII(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        nums.sort()

        n = len(nums)

        ans = nums[n - 1] - nums[0]

        for i in range(n - 1):
            maximum  = max( nums[i] + k, nums[n - 1] - k)
            minimum  = min(nums[0] + k, nums[i+1] - k)

            ans = min(ans , maximum - minimum)

        return ans