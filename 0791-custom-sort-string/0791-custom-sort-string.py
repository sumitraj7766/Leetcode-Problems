class Solution(object):
    def customSortString(self, order, s):
        """
        :type order: str
        :type s: str
        :rtype: str
        """
        
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch,0) + 1


        result = []

        for ch in order:
            if ch in freq:
                result.append(ch * freq[ch])
                del freq[ch]


        for ch in freq:
            result.append(ch * freq[ch])

        return "".join(result)