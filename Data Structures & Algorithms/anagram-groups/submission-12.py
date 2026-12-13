class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #same characters and diff order
        s_dict = defaultdict(list)
        for s in strs:
            count = [0] * 26# keep track of all characters in s with their frequency
            # go to specific index of character and increment the value
            for c in s:
                count[ord(c) - ord('a')] += 1
            s_dict[tuple(count)].append(s)
        return list(s_dict.values())

            # [abc, bca]: [[1110000...,], [111000....])
            # [aba, baa]: [[2100000...,], [210000....])
            
            

        