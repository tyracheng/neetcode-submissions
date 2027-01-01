class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map_ = {} # word sorted in alphabetical order, list of original words

        for i in range(len(strs)):
            s = "".join(sorted(strs[i]))
            if s not in map_:
                map_[s] = [strs[i]]
            else:
                map_[s].append(strs[i])

        list_ = list(map_.values())
        return list_

        
