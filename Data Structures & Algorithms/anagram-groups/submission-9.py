class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        s_dict = defaultdict(list)
        for s in strs:
            s_list = [0] * 26
            for c in s:
                s_list[ord(c) - ord('a')] += 1 #array representative of characters
            s_dict[tuple(s_list)].append(s)
        return list(s_dict.values())


        