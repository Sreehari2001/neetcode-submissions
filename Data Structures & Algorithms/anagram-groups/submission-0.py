class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq = {}
        for i in strs:
            x = ''.join(sorted(i))

            if x in freq:
                freq[x].append(i)
            else:
                freq[x] = [i]
        return list(freq.values())