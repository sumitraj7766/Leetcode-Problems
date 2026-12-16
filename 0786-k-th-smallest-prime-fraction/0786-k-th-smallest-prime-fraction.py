
class Solution(object):
    def kthSmallestPrimeFraction(self, arr, k):
        fractions = []
        n = len(arr)

        for i in range(n):
            for j in range(i + 1, n):
                fractions.append((float(arr[i]) / arr[j], arr[i], arr[j]))

        fractions.sort()

        return [fractions[k - 1][1], fractions[k - 1][2]]
