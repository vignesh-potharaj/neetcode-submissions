class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}
        for i in range(len(strs)):
            sort_str = "".join(sorted(strs[i]))
            if sort_str in map:
                map[sort_str].append(strs[i])
            else:
                map[sort_str] = [(strs[i])]
        return list(map.values())