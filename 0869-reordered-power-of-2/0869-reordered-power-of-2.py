
class Solution(object):
    def reorderedPowerOf2(self, n):
        """
        :type n: int
        :rtype: bool
        """

        def count_digits(num):
            count = [0] * 10

            while num > 0:
                digit = num % 10
                count[digit] += 1
                num //= 10

            return count

        target = count_digits(n)

        power = 1

        while power <= 10**9:
            if count_digits(power) == target:
                return True

            power *= 2

        return False
