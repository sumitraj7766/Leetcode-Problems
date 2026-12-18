
class Solution(object):
    def numFactoredBinaryTrees(self, arr):
        MOD = 10**9 + 7

        arr.sort()

        dp = {}
        
        for x in arr:
            dp[x] = 1

            for left in arr:
                if left >= x:
                    break

                if x % left == 0:
                    right = x // left

                    if right in dp:
                        dp[x] += dp[left] * dp[right]

            dp[x] %= MOD

        return sum(dp.values()) % MOD
