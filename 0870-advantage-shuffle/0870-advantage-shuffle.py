
class Solution(object):
    def advantageCount(self, nums1, nums2):
        nums1.sort()

        n = len(nums2)

        result = [0] * n

        indices = sorted(range(n), key=lambda i: nums2[i])

        left = 0
        right = n - 1

        for num in nums1:

            if num > nums2[indices[left]]:
                result[indices[left]] = num
                left += 1

            else:
                result[indices[right]] = num
                right -= 1

        return result
