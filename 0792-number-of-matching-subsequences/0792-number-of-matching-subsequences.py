
from bisect import bisect_right

class Solution(object):
    def numMatchingSubseq(self, s, words):
        positions = {}

        # Store indices of every character
        for i, ch in enumerate(s):
            if ch not in positions:
                positions[ch] = []

            positions[ch].append(i)

        count = 0

        for word in words:
            prev = -1
            found = True

            for ch in word:
                if ch not in positions:
                    found = False
                    break

                idx = bisect_right(positions[ch], prev)

                if idx == len(positions[ch]):
                    found = False
                    break

                prev = positions[ch][idx]

            if found:
                count += 1

        return count
