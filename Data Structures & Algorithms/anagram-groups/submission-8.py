class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        s_dict = defaultdict()
        for s in strs:
            s_list = [0] * 26
            for c in s:
                s_list[ord(c) - ord('a')] += 1 #array representative of characters
            if tuple(s_list) in s_dict:
                s_dict[tuple(s_list)].append(s)
            else:
                s_dict[tuple(s_list)] = []
                s_dict[tuple(s_list)].append(s)
        return list(s_dict.values())


        